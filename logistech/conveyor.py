"""
Conveyor Belt: FIFO Queue for processing incoming packages
"""
from collections import deque
from typing import Optional
from logistech.package import Package


class ConveyorBelt:
    """FIFO Queue implementation for processing packages in arrival order"""
    
    def __init__(self):
        self._queue = deque()
    
    def enqueue(self, package: Package) -> None:
        """
        Add a package to the conveyor belt (FIFO - First In, First Out)
        
        Args:
            package: The package to add to the queue
        """
        self._queue.append(package)
    
    def dequeue(self) -> Optional[Package]:
        """
        Remove and return the next package from the conveyor belt (FIFO)
        
        Returns:
            The next package in the queue, or None if queue is empty
        """
        if self.is_empty():
            return None
        return self._queue.popleft()
    
    def peek(self) -> Optional[Package]:
        """
        View the next package without removing it
        
        Returns:
            The next package in the queue, or None if queue is empty
        """
        if self.is_empty():
            return None
        return self._queue[0]
    
    def is_empty(self) -> bool:
        """Check if the conveyor belt is empty"""
        return len(self._queue) == 0
    
    def size(self) -> int:
        """Get the number of packages waiting on the conveyor belt"""
        return len(self._queue)
    
    def __repr__(self):
        return f"ConveyorBelt(size={self.size()})"

