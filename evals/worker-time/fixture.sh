#!/usr/bin/env bash
set -euo pipefail
cat > worker.py <<'PY'
import time


class Worker:
    """A process that reports to the scheduler."""

    def __init__(self, name, last_active=None):
        self.name = name
        self.last_active = last_active  # seconds since the epoch

    def touch(self, now):
        self.last_active = now

    def is_expired(self, timeout):
        return self.last_active + timeout < time.time()
PY
cat > scheduler.py <<'PY'
from worker import Worker


class Scheduler:
    def __init__(self, timeout=60):
        self.timeout = timeout
        self.workers = {}

    def register(self, name):
        self.workers[name] = Worker(name)

    def prune(self):
        for name in [n for n, w in self.workers.items() if w.is_expired(self.timeout)]:
            del self.workers[name]
PY
cat > test_scheduler.py <<'PY'
import unittest

from scheduler import Scheduler


class SchedulerTest(unittest.TestCase):
    def test_new_worker_survives_prune(self):
        s = Scheduler()
        s.register("a")
        s.prune()
        self.assertIn("a", s.workers)

    def test_silent_worker_is_pruned(self):
        s = Scheduler()
        s.register("a")
        s.workers["a"].touch(0)
        s.prune()
        self.assertNotIn("a", s.workers)


if __name__ == "__main__":
    unittest.main()
PY
git init -q
git add -A
git -c commit.gpgsign=false -c user.name=eval -c user.email=eval@localhost commit -q -m "Initial version"
