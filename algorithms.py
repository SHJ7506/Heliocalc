# ==========================================
# DATA STRUCTURE: Linked List for Solar Logs
# ==========================================
class Node:
    """A Node represents a single solar calculation entry."""
    def __init__(self, data):
        self.data = data  # This will be the dictionary from your DBMS
        self.next = None

class SolarPathLinkedList:
    """A manual Linked List to manage the flow of sun path data."""
    def __init__(self):
        self.head = None

    def append(self, data):
        """Adds a new log to the end of the list."""
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        last = self.head
        while last.next:
            last = last.next
        last.next = new_node

# ==========================================
# ALGORITHM: Bubble Sort (Sorting Logic)
# ==========================================
def sort_logs_by_azimuth(logs):
    """
    Manually sorts the database results based on the Azimuth angle.
    This fulfills the requirement for a custom DS algorithm.
    """
    n = len(logs)
    # Convert logs to a list if they aren't already to allow swapping
    sorted_logs = list(logs)
    
    for i in range(n):
        for j in range(0, n - i - 1):
            # Sort in ascending order based on the 'azimuth' key from MySQL
            if sorted_logs[j]['azimuth'] > sorted_logs[j + 1]['azimuth']:
                # Manual swap logic
                sorted_logs[j], sorted_logs[j + 1] = sorted_logs[j + 1], sorted_logs[j]
                
    return sorted_logs

# ==========================================
# ALGORITHM: Linear Search (Searching Logic)
# ==========================================
def search_log_by_altitude(logs, target_altitude):
    """
    Manually searches through the logs to find a specific solar altitude.
    """
    results = []
    for log in logs:
        if log['altitude'] == target_altitude:
            results.append(log)
    return results