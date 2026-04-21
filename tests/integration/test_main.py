import pytest

from app.models import DeveloperTask, ProductivityReport, TaskStatus


@pytest.mark.asyncio
@pytest.mark.integration
async def test_get_status(client):
    """Test the status endpoint returns ok."""
    resp = await client.get("/status")
    assert resp.status_code == 200
    assert resp.json() == {"status": "ok"}


@pytest.mark.asyncio
@pytest.mark.integration
async def test_get_all_tasks(client):
    """Test getting all tasks returns the list."""
    resp = await client.get("/tasks")
    assert resp.status_code == 200
    tasks = resp.json()
    assert isinstance(tasks, list)
    assert len(tasks) == 3
    assert tasks[0]["task_id"] == 1
    assert tasks[0]["status"] == "complete"


@pytest.mark.asyncio
@pytest.mark.integration
async def test_get_productivity_report(client):
    """Test getting the productivity report."""
    resp = await client.get("/report")
    assert resp.status_code == 200
    report = resp.json()
    assert report["total_tasks"] == 3
    assert report["completed_tasks"] == 1
    assert report["total_hours_spent"] == 21.5
    assert report["completion_rate"] == 0.33


@pytest.mark.asyncio
@pytest.mark.integration
async def test_log_task(client):
    """Test logging a new task."""
    new_task = {
        "task_id": 4,
        "title": "New task",
        "status": "pending",
        "hours_spent": 5.0
    }
    resp = await client.post("/log_task", json=new_task)
    assert resp.status_code == 200
    created = resp.json()
    assert created["task_id"] == 4
    assert created["title"] == "New task"

    # Check if added
    resp2 = await client.get("/tasks")
    tasks = resp2.json()
    assert len(tasks) == 4
    assert tasks[-1]["task_id"] == 4