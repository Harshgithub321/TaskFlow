




from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from django.http import HttpResponseForbidden, JsonResponse
from django.db.models import Q

from .models import Board, TaskList, Card, BoardMembership


# Get user's role in a board
def get_board_role(board, user):
    if board.owner == user:
        return "Owner"

    membership = BoardMembership.objects.filter(
        board=board,
        user=user
    ).first()

    if membership:
        return membership.role

    return None


# Get board if user has access
def get_accessible_board(board_id, user):
    return get_object_or_404(
        Board.objects.filter(
            Q(owner=user) | Q(memberships__user=user)
        ).distinct(),
        id=board_id
    )


# Dashboard
@login_required(login_url='/login/')
def dashboard(request):
    if request.method == "POST":
        name = request.POST.get("name", "").strip()

        if name:
            Board.objects.create(
                name=name,
                owner=request.user
            )

        return redirect("dashboard")

    boards = Board.objects.filter(
        Q(owner=request.user) |
        Q(memberships__user=request.user)
    ).distinct().order_by("-created_at")

    return render(request, "workspace/dashboard.html", {
        "boards": boards
    })


# Board detail
@login_required(login_url='/login/')
def board_detail(request, board_id):
    board = get_accessible_board(board_id, request.user)
    role = get_board_role(board, request.user)

    can_manage_board = role == "Owner"
    can_edit_tasks = role in ["Owner", "Member"]

    if request.method == "POST":

        if "list_name" in request.POST:
            if not can_manage_board:
                return HttpResponseForbidden("Permission denied")

            list_name = request.POST.get("list_name", "").strip()

            if list_name:
                TaskList.objects.create(
                    board=board,
                    name=list_name,
                    position=board.lists.count()
                )

        elif "task_title" in request.POST:
            if not can_edit_tasks:
                return HttpResponseForbidden("Permission denied")

            list_id = request.POST.get("list_id")

            task_list = get_object_or_404(
                TaskList,
                id=list_id,
                board=board
            )

            title = request.POST.get("task_title", "").strip()
            description = request.POST.get("description", "").strip()
            priority = request.POST.get("priority", "Medium")

            if title and priority in ["Low", "Medium", "High"]:
                Card.objects.create(
                    task_list=task_list,
                    title=title,
                    description=description,
                    priority=priority,
                    position=task_list.cards.count()
                )

        return redirect("board_detail", board_id=board.id)

    lists = board.lists.all().order_by("position")

    members = BoardMembership.objects.filter(
        board=board
    ).select_related("user")

    return render(request, "workspace/board_detail.html", {
        "board": board,
        "lists": lists,
        "role": role,
        "can_manage_board": can_manage_board,
        "can_edit_tasks": can_edit_tasks,
        "members": members
    })


# AI Board Summary
@login_required(login_url='/login/')
def ai_board_summary(request, board_id):
    board = get_accessible_board(board_id, request.user)

    cards = Card.objects.filter(
        task_list__board=board
    ).select_related("task_list")

    total_tasks = cards.count()

    # Tasks in Done list are considered completed
    completed = cards.filter(
        task_list__name__iexact="Done"
    ).count()

    pending = total_tasks - completed

    high_priority = cards.filter(
        priority__iexact="High"
    ).count()

    progress = (
        round((completed / total_tasks) * 100)
        if total_tasks > 0 else 0
    )

    if total_tasks == 0:
        summary = "No tasks available yet. Add tasks to get your board summary."
    else:
        summary = (
            f"Your board '{board.name}' has {total_tasks} tasks. "
            f"{completed} tasks are completed and {pending} tasks are pending. "
            f"There are {high_priority} high-priority tasks. "
            f"Overall completion progress is {progress}%."
        )

    return JsonResponse({
        "total_tasks": total_tasks,
        "completed": completed,
        "pending": pending,
        "high_priority": high_priority,
        "progress": progress,
        "summary": summary
    })


# Add member to board
@login_required(login_url='/login/')
@require_POST
def add_member(request, board_id):
    board = get_object_or_404(
        Board,
        id=board_id,
        owner=request.user
    )

    username = request.POST.get("username", "").strip()
    role = request.POST.get("role", "Viewer")

    if role not in ["Member", "Viewer"]:
        return HttpResponseForbidden("Invalid role")

    user = get_object_or_404(User, username=username)

    if user == request.user:
        return HttpResponseForbidden("Owner cannot be added as a member")

    BoardMembership.objects.update_or_create(
        board=board,
        user=user,
        defaults={"role": role}
    )

    return redirect("board_detail", board_id=board.id)


# Move card
@login_required(login_url='/login/')
@require_POST
def move_card(request, card_id):
    card = get_object_or_404(Card, id=card_id)
    board = card.task_list.board

    role = get_board_role(board, request.user)

    if role not in ["Owner", "Member"]:
        return HttpResponseForbidden("Permission denied")

    new_list_id = request.POST.get("list_id")

    new_list = get_object_or_404(
        TaskList,
        id=new_list_id,
        board=board
    )

    card.task_list = new_list
    card.position = new_list.cards.count()
    card.save()

    return redirect("board_detail", board_id=board.id)


# Delete card
@login_required(login_url='/login/')
@require_POST
def delete_card(request, card_id):
    card = get_object_or_404(Card, id=card_id)
    board = card.task_list.board

    if get_board_role(board, request.user) != "Owner":
        return HttpResponseForbidden("Permission denied")

    board_id = board.id
    card.delete()

    return redirect("board_detail", board_id=board_id)


# Delete list
@login_required(login_url='/login/')
@require_POST
def delete_list(request, list_id):
    task_list = get_object_or_404(TaskList, id=list_id)
    board = task_list.board

    if get_board_role(board, request.user) != "Owner":
        return HttpResponseForbidden("Permission denied")

    board_id = board.id
    task_list.delete()

    return redirect("board_detail", board_id=board_id)


# Edit card
@login_required(login_url='/login/')
def edit_card(request, card_id):
    card = get_object_or_404(Card, id=card_id)
    board = card.task_list.board

    role = get_board_role(board, request.user)

    if role not in ["Owner", "Member"]:
        return HttpResponseForbidden("Permission denied")

    board_id = board.id

    if request.method == "POST":
        title = request.POST.get("task_title", "").strip()
        description = request.POST.get("description", "").strip()
        priority = request.POST.get("priority", "Medium")

        if title and priority in ["Low", "Medium", "High"]:
            card.title = title
            card.description = description
            card.priority = priority
            card.save()

            return redirect("board_detail", board_id=board_id)

    return render(request, "workspace/edit_card.html", {
        "card": card
    })


# Signup
def signup(request):
    if request.user.is_authenticated:
        return redirect("dashboard")

    if request.method == "POST":
        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("dashboard")
    else:
        form = UserCreationForm()

    return render(request, "workspace/signup.html", {
        "form": form
    })


# Login
def user_login(request):
    if request.user.is_authenticated:
        return redirect("dashboard")

    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            login(request, form.get_user())
            return redirect("dashboard")
    else:
        form = AuthenticationForm()

    return render(request, "workspace/login.html", {
        "form": form
    })


# Logout
@require_POST
def user_logout(request):
    logout(request)
    return redirect("login")
