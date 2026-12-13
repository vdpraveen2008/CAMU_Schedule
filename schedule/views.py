from django.shortcuts import render


def home(request):
    schedule = [
        {
            "period": "1",
            "time": "08:30 – 09:20",
            "course_code": "MA2101",
            "subject": "Engineering Mathematics",
            "faculty": "Dr. Meena",
            "room": "4823",
            "kind": "class",
        },
        {
            "period": "2",
            "time": "09:20 – 10:10",
            "course_code": "CS2203",
            "subject": "Data Structures",
            "faculty": "Mr. Arun",
            "room": "5434",
            "kind": "class",
        },
        {
            "period": "Break",
            "time": "10:10 – 10:25",
            "subject": "Short break",
            "kind": "break",
        },
        {
            "period": "3",
            "time": "10:25 – 11:15",
            "course_code": "EC2102",
            "subject": "Digital Electronics",
            "faculty": "Ms. Priya",
            "room": "2871",
            "kind": "class",
        },
        {
            "period": "4",
            "time": "11:15 – 12:05",
            "course_code": "CS2203L",
            "subject": "Data Structures Lab",
            "faculty": "Mr. Arun",
            "room": "1731",
            "kind": "class",
        },
        {
            "period": "Lunch",
            "time": "12:05 – 12:50",
            "subject": "Lunch break",
            "kind": "lunch",
        },
        {
            "period": "5",
            "time": "12:50 – 13:40",
            "course_code": "HS2104",
            "subject": "Technical Communication",
            "faculty": "Dr. Kavitha",
            "room": "3545",
            "kind": "class",
        },
        {
            "period": "6",
            "time": "13:40 – 14:30",
            "course_code": "CS2205",
            "subject": "Web Technology",
            "faculty": "Ms. Nisha",
            "room": "2454",
            "kind": "class",
        },
    ]

    return render(request, "schedule/index.html", {"schedule": schedule})
