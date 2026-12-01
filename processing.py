import asyncio
import time
from concurrent.futures import ThreadPoolExecutor

from constants import JOB_DELAY_SECONDS, SAMPLE_STUDENT
from services import calculate_grade


def _save_record(s):
    return f"Saved record for {s['name']}"


def _grade_job(s):
    return f"Grade for {s['name']}: {calculate_grade(s['mark'])}"


def _prepare_report(s):
    return f"Report ready for {s['name']} (mark {s['mark']})"


def _send_notification(s):
    return f"Notification sent to {s['name']}"


JOBS = {
    "save_record": _save_record,
    "calculate_grade": _grade_job,
    "prepare_report": _prepare_report,
    "send_notification": _send_notification,
}


def _sync_job(job, student):
    time.sleep(JOB_DELAY_SECONDS)
    return job(student)


async def _async_job(job, student):
    await asyncio.sleep(JOB_DELAY_SECONDS)
    return job(student)


def run_sequential(student):
    return {name: _sync_job(job, student) for name, job in JOBS.items()}


def run_threaded(student):
    with ThreadPoolExecutor(max_workers=len(JOBS)) as pool:
        futures = {n: pool.submit(_sync_job, j, student) for n, j in JOBS.items()}
        return {name: f.result() for name, f in futures.items()}


async def _gather_jobs(student):
    results = await asyncio.gather(*(_async_job(j, student) for j in JOBS.values()))
    return dict(zip(JOBS.keys(), results))


def run_async(student):
    return asyncio.run(_gather_jobs(student))


RUNNERS = {"sequential": run_sequential, "threaded": run_threaded, "async": run_async}


def run_mode(mode: str) -> dict:
    """Run all four jobs in the chosen mode and return timing + results."""
    snapshot = dict(SAMPLE_STUDENT)
    start = time.perf_counter()
    results = RUNNERS[mode](snapshot)
    elapsed = round(time.perf_counter() - start, 2)
    return {"mode": mode, "elapsed_seconds": elapsed, "results": results}
