"""Scheduled background checks: run on an interval, report only when
the result changes. This is how the real agent watches deadlines,
prices and service health without spamming the user."""
import time, hashlib

def watch(check, report, interval_seconds=3600, rounds=None):
    last = None
    done = 0
    while rounds is None or done < rounds:
        result = check()
        digest = hashlib.sha256(str(result).encode()).hexdigest()
        if digest != last:
            report(result)
            last = digest
        done += 1
        if rounds is None or done < rounds:
            time.sleep(interval_seconds)
