# Ex08 CAMU Schedule using Bootstrap
## Date:13/12/2026

## AIM:
To design a responsive and visually appealing CAMU Schedule using Bootstrap.

## DESIGN STEPS:

### Step 1:
Clone the repository from GitHub.

### Step 2:
Create Django Admin project.

### Step 3:
Create a New App under the Django Admin project.

### Step 4:
Add the Bootstrap CDN link inside the ```<head>``` section.

### Step 5:
Insert a table element with Bootstrap table classes.

### Step 6:
Construct the complete table.

### Step 7:
Add a header/footer displaying copyright information.

### Step 8:
Publish the website in the LocalHost.

## PROGRAM :
~~~
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>CAMU Schedule | Daily Class Timetable</title>
  <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.9/dist/css/bootstrap.min.css" rel="stylesheet" integrity="sha384-yEPZ7jP9S0QKiUQ0m3jjsO4ProIW7wvR9gXkI7JOGa2XVsw53Yke2bsdkBbjmmiX" crossorigin="anonymous">
</head>
<body class="bg-light">
  <nav class="navbar navbar-expand-lg navbar-dark bg-primary shadow-sm" aria-label="Main navigation">
    <div class="container">
      <a class="navbar-brand fw-semibold" href="{% url 'schedule:home' %}">CAMU Schedule</a>
      <span class="navbar-text text-white-50 d-none d-sm-inline">Student timetable</span>
    </div>
  </nav>

  <main class="container py-4 py-lg-5">
    <header class="mb-4">
      <p class="text-primary fw-semibold mb-2">DAILY OVERVIEW</p>
      <h1 class="display-6 fw-bold mb-2">Class timetable</h1>
      <p class="text-secondary mb-0">A clear view of today's classes, timings, and locations.</p>
    </header>

    <section class="card border-0 shadow-sm mb-4" aria-labelledby="schedule-heading">
      <div class="card-body p-0">
        <div class="d-flex flex-column flex-md-row justify-content-between align-items-md-center gap-2 p-3 p-md-4">
          <div>
            <h2 class="h5 mb-1" id="schedule-heading">Today's schedule</h2>
            <p class="text-secondary small mb-0">Sample timetable — replace these details with your class schedule.</p>
          </div>
          <span class="badge rounded-pill text-bg-primary align-self-start align-self-md-center">6 periods</span>
        </div>

        <div class="table-responsive">
          <table class="table table-bordered table-striped table-hover align-middle mb-0">
            <caption class="visually-hidden">Sample daily class timetable</caption>
            <thead class="table-primary">
              <tr>
                <th scope="col">Period</th>
                <th scope="col">Time</th>
                <th scope="col">Course code</th>
                <th scope="col">Subject</th>
                <th scope="col">Faculty</th>
                <th scope="col">Room</th>
              </tr>
            </thead>
            <tbody>
              {% for item in schedule %}
                {% if item.kind == "break" %}
                  <tr class="table-warning">
                    <th scope="row">{{ item.period }}</th>
                    <td class="text-nowrap">{{ item.time }}</td>
                    <td colspan="4" class="text-center fw-semibold">{{ item.subject }}</td>
                  </tr>
                {% elif item.kind == "lunch" %}
                  <tr class="table-info">
                    <th scope="row">{{ item.period }}</th>
                    <td class="text-nowrap">{{ item.time }}</td>
                    <td colspan="4" class="text-center fw-semibold">{{ item.subject }}</td>
                  </tr>
                {% else %}
                  <tr>
                    <th scope="row">{{ item.period }}</th>
                    <td class="text-nowrap">{{ item.time }}</td>
                    <td><span class="badge text-bg-light border">{{ item.course_code }}</span></td>
                    <td class="fw-semibold">{{ item.subject }}</td>
                    <td>{{ item.faculty }}</td>
                    <td>{{ item.room }}</td>
                  </tr>
                {% endif %}
              {% empty %}
                <tr>
                  <td colspan="6" class="text-center text-secondary py-4">No classes are scheduled for today.</td>
                </tr>
              {% endfor %}
            </tbody>
          </table>
        </div>
      </div>
    </section>

    <p class="small text-secondary">On narrow screens, swipe horizontally to view all timetable columns.</p>
  </main>

  <footer class="border-top bg-white py-3">
    <div class="container d-flex flex-column flex-sm-row justify-content-between gap-1 small text-secondary">
      <span>Prepared by: <strong class="text-dark">PRAVEEN V D</strong></span>
      <span>CAMU Schedule · Responsive Web Design</span>
    </div>
  </footer>
</body>
</html>
~~~

## OUTPUT:
<img width="1882" height="910" alt="Screenshot 2026-12-13 204353" src="https://github.com/user-attachments/assets/56e09a08-2026-4389-8561-9ff009260b82" />


## RESULT:
A responsive and visually appealing CAMU Schedule web page using Bootstrap is designed successfully.

