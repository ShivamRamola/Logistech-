"""
Algorithmic Modules: Binary Search and Backtracking
"""
from typing import List, Optional, Tuple
from logistech.storage import StorageBin
from logistech.package import Package


def binary_search_best_fit(bins: List[StorageBin], package_size: float) -> Optional[StorageBin]:
    """
    Module A: Binary Search for Best-Fit Bin Selection
    
    Goal: Minimize wasted shelf space by finding the smallest bin that fits the package.
    Time Complexity: O(log N) - critical for 1 million bins
    
    Args:
        bins: Sorted list of StorageBins (must be sorted by capacity)
        package_size: Size of the package to store
        
    Returns:
        The smallest bin that can fit the package, or None if no bin is large enough
    """
    if not bins or package_size <= 0:
        return None
    
    left, right = 0, len(bins) - 1
    best_fit = None
    best_fit_index = -1
    
    while left <= right:
        mid = (left + right) // 2
        
        if bins[mid].capacity >= package_size:
            # This bin can fit the package - it's a candidate
            best_fit = bins[mid]
            best_fit_index = mid
            # Try to find a smaller bin that still fits
            right = mid - 1
        else:
            # This bin is too small, search in the right half
            left = mid + 1
    
    return best_fit


def backtracking_cargo_loader(
    packages: List[Package],
    truck_capacity: float,
    fragile_bundles: Optional[List[List[Package]]] = None
) -> Tuple[bool, List[Package]]:
    """
    Module B: Backtracking Algorithm for Cargo Loading
    
    Goal: Optimize truck space by determining if a set of packages can fit.
    Uses backtracking to try different combinations and find a valid solution.
    
    Logic:
    - Recursively try to fit packages
    - If a package fits, subtract space and recurse
    - If truck overflows, backtrack and try a different combination
    - Fragile bundles must be shipped together or not at all
    
    Args:
        packages: List of packages to load
        truck_capacity: Remaining capacity of the truck
        fragile_bundles: Optional list of fragile package bundles that must be shipped together
        
    Returns:
        Tuple of (success: bool, loaded_packages: List[Package])
    """
    if fragile_bundles is None:
        fragile_bundles = []
    
    # Track which packages are in fragile bundles
    fragile_package_map = {}
    for bundle in fragile_bundles:
        for pkg in bundle:
            fragile_package_map[pkg.tracking_id] = bundle
    
    def can_fit_bundle(bundle: List[Package], remaining_capacity: float) -> bool:
        """Check if a fragile bundle can fit in the remaining capacity"""
        bundle_size = sum(pkg.size for pkg in bundle)
        return bundle_size <= remaining_capacity
    
    def backtrack(
        remaining_packages: List[Package],
        remaining_capacity: float,
        loaded: List[Package],
        used_fragile_bundles: set
    ) -> Tuple[bool, List[Package]]:
        """
        Recursive backtracking function
        
        Args:
            remaining_packages: Packages not yet considered
            remaining_capacity: Available space in truck
            loaded: Currently loaded packages
            used_fragile_bundles: Set of fragile bundle IDs already used
            
        Returns:
            Tuple of (success: bool, loaded_packages: List[Package])
        """
        # Base case: all packages processed
        if not remaining_packages:
            return True, loaded
        
        # Try each remaining package
        for i, package in enumerate(remaining_packages):
            # Check if this package is part of a fragile bundle
            if package.tracking_id in fragile_package_map:
                bundle = fragile_package_map[package.tracking_id]
                bundle_id = id(bundle)
                
                # If bundle already used, skip
                if bundle_id in used_fragile_bundles:
                    continue
                
                # Try to fit the entire bundle
                if can_fit_bundle(bundle, remaining_capacity):
                    # Load entire bundle
                    bundle_size = sum(pkg.size for pkg in bundle)
                    new_remaining = [p for p in remaining_packages if p not in bundle]
                    
                    # Recurse with bundle loaded
                    success, result = backtrack(
                        new_remaining,
                        remaining_capacity - bundle_size,
                        loaded + bundle,
                        used_fragile_bundles | {bundle_id}
                    )
                    
                    if success:
                        return True, result
                    # Backtrack: bundle didn't work, continue to next option
                else:
                    # Bundle doesn't fit, skip this package (can't load bundle partially)
                    continue
            else:
                # Regular package (not in a fragile bundle)
                if package.size <= remaining_capacity:
                    # Try loading this package
                    new_remaining = remaining_packages[:i] + remaining_packages[i+1:]
                    
                    success, result = backtrack(
                        new_remaining,
                        remaining_capacity - package.size,
                        loaded + [package],
                        used_fragile_bundles
                    )
                    
                    if success:
                        return True, result
                    # Backtrack: this package didn't lead to a solution
                # If package doesn't fit, skip it
        
        # No valid combination found
        return False, loaded
    
    # Start backtracking
    success, loaded_packages = backtrack(packages, truck_capacity, [], set())
    return success, loaded_packages

