from fastapi import APIRouter, Depends, Request
from fastapi.responses import HTMLResponse
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import get_demo_user
from app.models import Device, DiaryEntry, Recommendation

router = APIRouter(tags=["pages"])


@router.get("/dashboard", response_class=HTMLResponse, include_in_schema=False)
def dashboard_page(request: Request, db: Session = Depends(get_db)):
    user = get_demo_user(db)
    devices = db.query(Device).filter(Device.user_id == user.id).all()
    diary_entries = db.query(DiaryEntry).filter(DiaryEntry.user_id == user.id).order_by(
        DiaryEntry.created_at.desc()).limit(5).all()
    recommendations = db.query(Recommendation).filter(Recommendation.user_id == user.id).order_by(
        Recommendation.created_at.desc()).limit(5).all()

    html = f"""
    <!DOCTYPE html>
    <html lang="ru">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>HealthNavigator — Дашборд</title>
        <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
        <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.0/font/bootstrap-icons.css">
        <style>
            body {{ background: #f0f2f5; }}
            .navbar-brand {{ font-weight: bold; }}
            .card {{ border-radius: 12px; box-shadow: 0 2px 8px rgba(0,0,0,0.08); border: none; }}
            .stat-card {{ text-align: center; padding: 20px; }}
            .stat-card .number {{ font-size: 2.5rem; font-weight: bold; }}
            .stat-card .label {{ color: #6c757d; font-size: 0.9rem; }}
            .stat-card .icon {{ font-size: 2rem; color: #0d6efd; }}
            .list-group-item {{ border-left: 4px solid #0d6efd; margin-bottom: 4px; border-radius: 8px; }}
        </style>
    </head>
    <body>
        <nav class="navbar navbar-expand-lg navbar-dark bg-primary">
            <div class="container">
                <a class="navbar-brand" href="/dashboard"><i class="bi bi-heart-pulse"></i> HealthNavigator</a>
                <div class="navbar-nav ms-auto">
                    <a class="nav-link active" href="/dashboard"><i class="bi bi-speedometer2"></i> Дашборд</a>
                        <a class="nav-link" href="/metrics"><i class="bi bi-graph-up"></i> Показатели</a>
                    <a class="nav-link" href="/devices"><i class="bi bi-watch"></i> Устройства</a>
                    <a class="nav-link" href="/diary"><i class="bi bi-journal"></i> Дневник</a>
                    <a class="nav-link" href="/docs" target="_blank"><i class="bi bi-code-square"></i> API</a>
                </div>
            </div>
        </nav>

        <main class="container py-4">
            <div class="row mb-4">
                <div class="col">
                    <h1><i class="bi bi-speedometer2 text-primary"></i> Дашборд здоровья</h1>
                    <p class="text-muted">Привет, {user.name}! Вот ваш обзор.</p>
                </div>
            </div>

            <div class="row g-4">
                <div class="col-md-3">
                    <div class="card stat-card">
                        <div><i class="bi bi-heart icon"></i></div>
                        <div class="number">72</div>
                        <div class="label">Пульс (уд/мин)</div>
                    </div>
                </div>
                <div class="col-md-3">
                    <div class="card stat-card">
                        <div><i class="bi bi-shoe-prints icon"></i></div>
                        <div class="number">8 432</div>
                        <div class="label">Шаги</div>
                    </div>
                </div>
                <div class="col-md-3">
                    <div class="card stat-card">
                        <div><i class="bi bi-moon icon"></i></div>
                        <div class="number">7.5</div>
                        <div class="label">Сон (часов)</div>
                    </div>
                </div>
                <div class="col-md-3">
                    <div class="card stat-card">
                        <div><i class="bi bi-droplet icon"></i></div>
                        <div class="number">120/80</div>
                        <div class="label">Давление</div>
                    </div>
                </div>
            </div>

            <div class="row mt-4">
                <div class="col-md-6">
                    <div class="card p-3">
                        <h5><i class="bi bi-watch"></i> Устройства ({len(devices)})</h5>
                        <div class="list-group">
                            {''.join([f'<div class="list-group-item d-flex justify-content-between"><span><i class="bi bi-{"check-circle-fill text-success" if d.status == "connected" else "x-circle-fill text-danger"}"></i> {d.name}</span><span class="badge bg-secondary">{d.device_type}</span></div>' for d in devices]) if devices else '<p class="text-muted">Нет устройств</p>'}
                        </div>
                    </div>
                </div>
                <div class="col-md-6">
                    <div class="card p-3">
                        <h5><i class="bi bi-lightbulb"></i> Рекомендации</h5>
                        <div class="list-group">
                            {''.join([f'<div class="list-group-item"><strong>{r.title}</strong><p class="mb-0 text-muted small">{r.description[:100]}...</p></div>' for r in recommendations]) if recommendations else '<p class="text-muted">Нет рекомендаций</p>'}
                        </div>
                    </div>
                </div>
            </div>
        </main>
        <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/js/bootstrap.bundle.min.js"></script>
    </body>
    </html>
    """
    return HTMLResponse(content=html)


@router.get("/devices", response_class=HTMLResponse, include_in_schema=False)
def devices_page(request: Request, db: Session = Depends(get_db)):
    user = get_demo_user(db)
    devices = db.query(Device).filter(Device.user_id == user.id).all()

    html = f"""
    <!DOCTYPE html>
    <html lang="ru">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>HealthNavigator — Устройства</title>
        <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
        <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.0/font/bootstrap-icons.css">
    </head>
    <body>
        <nav class="navbar navbar-expand-lg navbar-dark bg-primary">
            <div class="container">
                <a class="navbar-brand" href="/dashboard"><i class="bi bi-heart-pulse"></i> HealthNavigator</a>
                <div class="navbar-nav ms-auto">
                    <a class="nav-link" href="/dashboard"><i class="bi bi-speedometer2"></i> Дашборд</a>
                    <a class="nav-link" href="/metrics"><i class="bi bi-graph-up"></i> Показатели</a>
                    <a class="nav-link active" href="/devices"><i class="bi bi-watch"></i> Устройства</a>
                    <a class="nav-link" href="/diary"><i class="bi bi-journal"></i> Дневник</a>
                    <a class="nav-link" href="/docs" target="_blank"><i class="bi bi-code-square"></i> API</a>
                </div>
            </div>
        </nav>

        <main class="container py-4">
            <h1><i class="bi bi-watch text-primary"></i> Носимые устройства</h1>
            <p class="text-muted">Управляйте подключёнными устройствами.</p>

            <div class="row g-4">
                <div class="col-md-4">
                    <div class="card p-3">
                        <h5><i class="bi bi-plus-circle"></i> Добавить устройство</h5>
                        <form id="device-form">
                            <div class="mb-2"><input type="text" name="name" class="form-control" placeholder="Название" required></div>
                            <div class="mb-2">
                                <select name="device_type" class="form-select" required>
                                    <option value="smartwatch">Смарт-часы</option>
                                    <option value="fitness_band">Фитнес-браслет</option>
                                    <option value="blood_pressure_monitor">Тонометр</option>
                                </select>
                            </div>
                            <button type="submit" class="btn btn-primary w-100">Подключить</button>
                        </form>
                    </div>
                </div>
                <div class="col-md-8">
                    <div class="card p-3">
                        <h5><i class="bi bi-list"></i> Подключённые устройства</h5>
                        <div id="device-list">
                            {''.join([f'<div class="list-group-item d-flex justify-content-between"><div><i class="bi bi-{"check-circle-fill text-success" if d.status == "connected" else "x-circle-fill text-danger"}"></i> <strong>{d.name}</strong> <span class="badge bg-secondary">{d.device_type}</span></div><button class="btn btn-danger btn-sm" onclick="deleteDevice({d.id})">Удалить</button></div>' for d in devices]) if devices else '<p class="text-muted">Нет устройств</p>'}
                        </div>
                    </div>
                </div>
            </div>
        </main>

        <script>
        document.getElementById('device-form').addEventListener('submit', async (e) => {{
            e.preventDefault();
            const form = e.target;
            const body = {{ name: form.name.value, device_type: form.device_type.value, status: 'connected' }};
            const res = await fetch('/api/devices/', {{ method: 'POST', headers: {{ 'Content-Type': 'application/json' }}, body: JSON.stringify(body) }});
            if (res.ok) location.reload(); else alert('Ошибка');
        }});
        async function deleteDevice(id) {{
            if (!confirm('Удалить устройство?')) return;
            const res = await fetch(`/api/devices/${{id}}`, {{ method: 'DELETE' }});
            if (res.ok) location.reload(); else alert('Ошибка');
        }}
        </script>
        <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/js/bootstrap.bundle.min.js"></script>
    </body>
    </html>
    """
    return HTMLResponse(content=html)


@router.get("/diary", response_class=HTMLResponse, include_in_schema=False)
def diary_page(request: Request, db: Session = Depends(get_db)):
    user = get_demo_user(db)
    entries = db.query(DiaryEntry).filter(DiaryEntry.user_id == user.id).order_by(DiaryEntry.created_at.desc()).all()
    recommendations = db.query(Recommendation).filter(Recommendation.user_id == user.id).order_by(
        Recommendation.created_at.desc()).limit(10).all()

    entries_html = ""
    for e in entries:
        mood_badge = {"excellent": "success", "good": "primary", "neutral": "secondary", "bad": "warning",
                      "terrible": "danger"}.get(e.mood, "secondary")
        entries_html += f"""
        <div class="list-group-item">
            <div class="d-flex justify-content-between">
                <span class="badge bg-{mood_badge}">{e.mood}</span>
                <small class="text-muted">{e.created_at.strftime('%d.%m.%Y %H:%M')}</small>
            </div>
            {f'<p class="mb-1"><strong>Симптомы:</strong> {e.symptoms}</p>' if e.symptoms else ''}
            {f'<p class="mb-0">{e.notes}</p>' if e.notes else ''}
        </div>
        """

    html = f"""
    <!DOCTYPE html>
    <html lang="ru">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>HealthNavigator — Дневник</title>
        <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
        <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.0/font/bootstrap-icons.css">
    </head>
    <body>
        <nav class="navbar navbar-expand-lg navbar-dark bg-primary">
            <div class="container">
                <a class="navbar-brand" href="/dashboard"><i class="bi bi-heart-pulse"></i> HealthNavigator</a>
                <div class="navbar-nav ms-auto">
                    <a class="nav-link" href="/dashboard"><i class="bi bi-speedometer2"></i> Дашборд</a>
                    <a class="nav-link" href="/metrics"><i class="bi bi-graph-up"></i> Показатели</a>
                    <a class="nav-link" href="/devices"><i class="bi bi-watch"></i> Устройства</a>
                    <a class="nav-link active" href="/diary"><i class="bi bi-journal"></i> Дневник</a>
                    <a class="nav-link" href="/docs" target="_blank"><i class="bi bi-code-square"></i> API</a>
                </div>
            </div>
        </nav>

        <main class="container py-4">
            <h1><i class="bi bi-journal text-primary"></i> Дневник самочувствия</h1>
            <p class="text-muted">Записывайте настроение, симптомы и заметки.</p>

            <div class="row g-4">
                <div class="col-md-4">
                    <div class="card p-3">
                        <h5><i class="bi bi-pencil"></i> Новая запись</h5>
                        <form id="diary-form">
                            <div class="mb-2">
                                <select name="mood" class="form-select" required>
                                    <option value="excellent">Отлично</option>
                                    <option value="good">Хорошо</option>
                                    <option value="neutral" selected>Нейтрально</option>
                                    <option value="bad">Плохо</option>
                                    <option value="terrible">Ужасно</option>
                                </select>
                            </div>
                            <div class="mb-2"><input type="text" name="symptoms" class="form-control" placeholder="Симптомы"></div>
                            <div class="mb-2"><textarea name="notes" class="form-control" rows="3" placeholder="Заметки..."></textarea></div>
                            <button type="submit" class="btn btn-primary w-100">Сохранить</button>
                        </form>
                    </div>
                </div>
                <div class="col-md-8">
                    <div class="card p-3">
                        <h5><i class="bi bi-clock-history"></i> История записей</h5>
                        <div class="list-group">
                            {entries_html if entries else '<p class="text-muted">Нет записей</p>'}
                        </div>
                    </div>
                </div>
            </div>

            <div class="card p-3 mt-4">
                <h5><i class="bi bi-lightbulb"></i> Рекомендации</h5>
                <div class="list-group">
                    {''.join([f'<div class="list-group-item"><strong>{r.title}</strong><p class="mb-0 text-muted small">{r.description}</p></div>' for r in recommendations]) if recommendations else '<p class="text-muted">Нет рекомендаций</p>'}
                </div>
            </div>
        </main>

        <script>
        document.getElementById('diary-form').addEventListener('submit', async (e) => {{
            e.preventDefault();
            const form = e.target;
            const body = {{ mood: form.mood.value, symptoms: form.symptoms.value || null, notes: form.notes.value || null }};
            const res = await fetch('/api/diary/', {{ method: 'POST', headers: {{ 'Content-Type': 'application/json' }}, body: JSON.stringify(body) }});
            if (res.ok) location.reload(); else alert('Ошибка');
        }});
        </script>
        <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/js/bootstrap.bundle.min.js"></script>
    </body>
    </html>
    """
    return HTMLResponse(content=html)


@router.get("/metrics", response_class=HTMLResponse, include_in_schema=False)
def metrics_page(request: Request, db: Session = Depends(get_db)):
    user = get_demo_user(db)

    from app.models import Metric
    from datetime import datetime, timedelta

    # Получаем данные за последние 7 дней
    since = datetime.now() - timedelta(days=7)
    metrics = db.query(Metric).filter(
        Metric.user_id == user.id,
        Metric.recorded_at >= since
    ).order_by(Metric.recorded_at.asc()).all()

    # Группируем по дням и типам
    days = []
    hr_data = []
    steps_data = []
    bp_sys = []
    bp_dia = []
    dates = []

    for day in range(7, -1, -1):
        date = datetime.now() - timedelta(days=day)
        date_str = date.strftime('%d.%m')
        dates.append(date_str)

        day_metrics = [m for m in metrics if m.recorded_at.date() == date.date()]

        hr = [m for m in day_metrics if m.metric_type == "heart_rate"]
        hr_data.append(int(hr[0].value) if hr else 0)

        steps = [m for m in day_metrics if m.metric_type == "steps"]
        steps_data.append(int(steps[0].value) if steps else 0)

        bp = [m for m in day_metrics if m.metric_type == "blood_pressure"]
        if bp:
            bp_sys.append(int(bp[0].value))
            bp_dia.append(int(bp[0].value_secondary))
        else:
            bp_sys.append(0)
            bp_dia.append(0)

    # Текущие значения
    latest_hr = db.query(Metric).filter(Metric.user_id == user.id, Metric.metric_type == "heart_rate").order_by(
        Metric.recorded_at.desc()).first()
    latest_steps = db.query(Metric).filter(Metric.user_id == user.id, Metric.metric_type == "steps").order_by(
        Metric.recorded_at.desc()).first()
    current_hr = int(latest_hr.value) if latest_hr else 72
    current_steps = int(latest_steps.value) if latest_steps else 0

    html = f"""
    <!DOCTYPE html>
    <html lang="ru">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>HealthNavigator — Показатели</title>
        <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
        <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.0/font/bootstrap-icons.css">
        <script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.7/dist/chart.umd.min.js"></script>
        <style>
            body {{ background: #f0f2f5; }}
            .navbar-brand {{ font-weight: bold; }}
            .card {{ border-radius: 12px; box-shadow: 0 2px 8px rgba(0,0,0,0.08); border: none; }}
            .stat-card {{ text-align: center; padding: 15px; }}
            .stat-card .number {{ font-size: 1.8rem; font-weight: bold; }}
            .stat-card .label {{ color: #6c757d; font-size: 0.8rem; }}
        </style>
    </head>
    <body>
        <nav class="navbar navbar-expand-lg navbar-dark bg-primary">
            <div class="container">
                <a class="navbar-brand" href="/dashboard"><i class="bi bi-heart-pulse"></i> HealthNavigator</a>
                <div class="navbar-nav ms-auto">
                    <a class="nav-link" href="/dashboard"><i class="bi bi-speedometer2"></i> Дашборд</a>
                    <a class="nav-link active" href="/metrics"><i class="bi bi-graph-up"></i> Показатели</a>
                    <a class="nav-link" href="/devices"><i class="bi bi-watch"></i> Устройства</a>
                    <a class="nav-link" href="/diary"><i class="bi bi-journal"></i> Дневник</a>
                    <a class="nav-link" href="/docs" target="_blank"><i class="bi bi-code-square"></i> API</a>
                </div>
            </div>
        </nav>

        <main class="container py-4">
            <h1><i class="bi bi-graph-up text-primary"></i> Показатели браслета</h1>

            <div class="row g-3 mb-4">
                <div class="col-md-4">
                    <div class="card stat-card">
                        <div class="label">Шаги за сегодня</div>
                        <div class="number">{current_steps:,}</div>
                        <div class="label">шагов</div>
                    </div>
                </div>
                <div class="col-md-4">
                    <div class="card stat-card">
                        <div class="label">Текущий пульс</div>
                        <div class="number">{current_hr}</div>
                        <div class="label">уд/мин</div>
                    </div>
                </div>
                <div class="col-md-4">
                    <div class="card stat-card">
                        <div class="label">Активность</div>
                        <div class="number">{(current_steps / 10000 * 100):.0f}%</div>
                        <div class="label">от нормы 10 000 шагов</div>
                    </div>
                </div>
            </div>

            <div class="row g-4">
                <div class="col-md-6">
                    <div class="card p-3">
                        <h5>Активность (неделя)</h5>
                        <canvas id="stepsChart"></canvas>
                    </div>
                </div>
                <div class="col-md-6">
                    <div class="card p-3">
                        <h5>Динамика пульса</h5>
                        <canvas id="heartChart"></canvas>
                    </div>
                </div>
                <div class="col-md-12">
                    <div class="card p-3">
                        <h5>Динамика давления</h5>
                        <canvas id="bpChart"></canvas>
                    </div>
                </div>
            </div>
        </main>

        <script>
        const dates = {dates};
        const stepsData = {steps_data};
        const hrData = {hr_data};
        const bpSys = {bp_sys};
        const bpDia = {bp_dia};

        // Шаги
        new Chart(document.getElementById('stepsChart'), {{
            type: 'line',
            data: {{
                labels: dates,
                datasets: [{{
                    label: 'Шаги',
                    data: stepsData,
                    borderColor: '#2ecc71',
                    backgroundColor: 'rgba(46, 204, 113, 0.2)',
                    fill: true,
                    tension: 0.3
                }}]
            }},
            options: {{
                responsive: true,
                plugins: {{ legend: {{ display: false }} }}
            }}
        }});

        // Пульс
        new Chart(document.getElementById('heartChart'), {{
            type: 'line',
            data: {{
                labels: dates,
                datasets: [{{
                    label: 'Пульс',
                    data: hrData,
                    borderColor: '#e74c3c',
                    backgroundColor: 'rgba(231, 76, 60, 0.2)',
                    fill: true,
                    tension: 0.3
                }}]
            }},
            options: {{
                responsive: true,
                plugins: {{ legend: {{ display: false }} }}
            }}
        }});

        // Давление
        new Chart(document.getElementById('bpChart'), {{
            type: 'line',
            data: {{
                labels: dates,
                datasets: [
                    {{
                        label: 'Систолическое',
                        data: bpSys,
                        borderColor: '#e74c3c',
                        tension: 0.3
                    }},
                    {{
                        label: 'Диастолическое',
                        data: bpDia,
                        borderColor: '#3498db',
                        tension: 0.3
                    }}
                ]
            }},
            options: {{
                responsive: true,
                plugins: {{ legend: {{ position: 'top' }} }}
            }}
        }});
        </script>
        <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/js/bootstrap.bundle.min.js"></script>
    </body>
    </html>
    """
    return HTMLResponse(content=html)
