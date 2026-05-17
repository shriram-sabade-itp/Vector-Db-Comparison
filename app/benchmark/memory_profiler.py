import psutil
import os
import threading
import time


class MemoryMonitor:

    def __init__(self, interval=0.1):

        self.interval = interval

        self.process = psutil.Process(
            os.getpid()
        )

        self.running = False

        self.peak_memory = 0

        self.thread = None

    # -----------------------------------
    # MONITOR LOOP
    # -----------------------------------
    def _monitor(self):

        while self.running:

            current_memory = (
                self.process.memory_info().rss
                / 1024
                / 1024
            )

            if current_memory > self.peak_memory:

                self.peak_memory = (
                    current_memory
                )

            time.sleep(self.interval)

    # -----------------------------------
    # START
    # -----------------------------------
    def start(self):

        self.running = True

        self.thread = threading.Thread(
            target=self._monitor
        )

        self.thread.start()

    # -----------------------------------
    # STOP
    # -----------------------------------
    def stop(self):

        self.running = False

        self.thread.join()

    # -----------------------------------
    # GET PEAK MEMORY
    # -----------------------------------
    def get_peak_memory(self):

        return round(
            self.peak_memory,
            2
        )