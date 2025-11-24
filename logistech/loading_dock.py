"""
Loading Dock: LIFO Stack for truck loading operations
"""
from typing import Optional, List
from logistech.package import Package


class LoadingDock:
    """LIFO Stack implementation for truck loading (Last In, First Out)"""
    
    def __init__(self):
        self._stack = []
    
    def push(self, package: Package) -> None:
        """
        Load a package onto the truck (LIFO - Last In, First Out)
        
        Args:
            package: The package to load
        """
        self._stack.append(package)
    
    def pop(self) -> Optional[Package]:
        """
        Unload the most recently loaded package from the truck (LIFO)
        
        Returns:
            The most recently loaded package, or None if stack is empty
        """
        if self.is_empty():
            return None
        return self._stack.pop()
    
    def peek(self) -> Optional[Package]:
        """
        View the top package without removing it
        
        Returns:
            The top package, or None if stack is empty
        """
        if self.is_empty():
            return None
        return self._stack[-1]
    
    def is_empty(self) -> bool:
        """Check if the loading dock stack is empty"""
        return len(self._stack) == 0
    
    def size(self) -> int:
        """Get the number of packages currently loaded"""
        return len(self._stack)
    
    def rollback_load(self, count: int) -> List[Package]:
        """
        Rollback the last N packages loaded (useful for error recovery)
        
        Args:
            count: Number of packages to rollback
            
        Returns:
            List of packages that were rolled back
        """
        rolled_back = []
        for _ in range(min(count, self.size())):
            package = self.pop()
            if package:
                rolled_back.append(package)
        return rolled_back
    
    def get_all_packages(self) -> List[Package]:
        """Get all packages currently in the stack (for inspection)"""
        return self._stack.copy()
    
    def clear(self) -> None:
        """Clear all packages from the loading dock"""
        self._stack.clear()
    
    def __repr__(self):
        return f"LoadingDock(size={self.size()})"

