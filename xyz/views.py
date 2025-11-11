from django.shortcuts import render
from django.utils import timezone
from .models import Course

def course_list(request):
    now = timezone.now()
    courses = Course.objects.all().order_by('start_time')

    course_data = []
    for c in courses:
        if c.start_time <= now <= c.end_time:
            status = 'ongoing'
            color = 'yellow'
            diff_seconds = (c.end_time - now).total_seconds()
        elif now < c.start_time:
            diff_hours = (c.start_time - now).total_seconds() / 3600
            if diff_hours <= 2:
                status = 'soon'
                color = 'green'
            else:
                status = 'upcoming'
                color = 'blue'
            diff_seconds = (c.start_time - now).total_seconds()
        else:
            status = 'ended'
            color = 'gray'
            diff_seconds = (now - c.end_time).total_seconds() * -1

        course_data.append({
            'name': c.name,
            'start': c.start_time,
            'end': c.end_time,
            'status': status,
            'color': color,
            'diff_seconds': diff_seconds,
        })

    return render(request, 'course.html', {'courses': course_data})
