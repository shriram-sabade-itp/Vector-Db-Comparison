class MetricsStore:
    def __init__(self):
        self.data = {
            "ingestion_time": {},
            "query_latency": {},
            "recall": {},
            "memory": {}
        }

    def add(self, metric_type, db_name, value):
        if db_name not in self.data[metric_type]:
            self.data[metric_type][db_name] = []

        self.data[metric_type][db_name].append(value)

    def get(self):
        return self.data