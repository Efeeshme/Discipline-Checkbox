from django.shortcuts import render, redirect
from .models import Habits

def index(request):

    if request.method == "POST":
        obligation = request.POST.get("obligation")
        status = request.POST.get("status")
        if obligation and status:
            Habits.objects.create(Obligation=obligation, Status=status)
            return redirect("index")

    habits = Habits.objects.all()

    total = habits.count()
    done = habits.filter(Status="DONE").count()

    reward_threshold = 5
    reward_unlocked = done >= reward_threshold

    context = {
        "habits": habits,
        "done": done,
        "total": total,
        "reward_unlocked": reward_unlocked,
    }

    return render(request, "app/index.html", context)


def habit_done(request, pk):
    habit = Habits.objects.get(pk=pk)
    habit.Status = "DONE"
    habit.save()
    return redirect("index")


def habit_notdone(request, pk):
    habit = Habits.objects.get(pk=pk)
    habit.Status = "HASN'T DONE"
    habit.save()
    return redirect("index")


def habit_delete(request, pk):
    habit = Habits.objects.get(pk=pk)
    habit.delete()
    return redirect("index")