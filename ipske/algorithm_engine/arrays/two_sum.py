import time


class TwoSumSolver:
    """
    Two Sum solver using a hash map.

    Time Complexity: O(n)
    Space Complexity: O(n)
    """

    def __init__(self):
        self._seen = {}
        self._start_time = None
        self._end_time = None

    def reset(self):
        self._seen.clear()
        self._start_time = None
        self._end_time = None

    def solve(self, numbers, target):
        self.reset() 

        for idx, number in enumerate(numbers):
            complement = target - number

            if complement in self._seen:
                return self._seen[complement], idx

            self._seen[number] = idx

        return None

    def solve_with_timing(self, numbers, target):
        self._start_time = time.perf_counter()
        result = self.solve(numbers, target)
        self._end_time = time.perf_counter()
        return result

    def get_timing_info(self):
        if self._start_time is None or self._end_time is None:
            return None

        return {
            "time_taken_sec": round(self._end_time - self._start_time, 8)
        }

    def get_space_info(self):
        return {
            "space_complexity": "O(n)",
            "current_hash_size": len(self._seen)
        }
