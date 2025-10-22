# Connected Component Labeling (CCL)

A Python implementation of the Connected Component Labeling algorithm, designed for image processing and computer vision tasks. This library efficiently identifies and labels connected components in a 2D binary image using a two-pass approach with Union-Find data structure for optimal performance.

## Features

- **Multiple Connectivity Modes**: Supports N4 (4-connectivity), ND (diagonal-only), and N8 (8-connectivity) neighbor definitions.
- **Efficient Merging**: Utilizes Union-Find with path compression and union-by-rank for O(α(n)) amortized time complexity on merges.
- **Flexible Input**: Accepts 2D lists representing image buffers and customizable foreground value sets.
- **Two-Pass Algorithm**: First pass assigns temporary labels and records equivalences; second pass resolves labels into final components.
- **Comprehensive Testing**: Includes built-in test cases with expected outputs for validation.

### Requirements
- Python 3.10 or higher (for `match` statement support)

### Setup
1. Clone or download the repository.
2. Ensure Python 3.10+ is installed.
3. Run the script directly: `python ccl.py`

## Usage

### Basic Example

```python
from ccl import ccl

# Define a binary image buffer (0 = background, 1 = foreground)
buffer = [
    [0, 0, 1, 1, 0, 0, 1, 1],
    [0, 0, 1, 1, 0, 0, 0, 0],
    [1, 1, 0, 0, 1, 1, 0, 0],
    [1, 1, 0, 0, 1, 1, 0, 0],
]

# Specify foreground values
cs = [1]

# Run CCL with N4 connectivity
labels = ccl(buffer, cs, mode="n4")

# Print results
for label in labels:
    print(f"Label {label.id}: {label.members}")
```

### Connectivity Modes

- **N4**: Considers north and west neighbors (4-connectivity).
- **ND**: Considers north-west and north-east neighbors (diagonal-only).
- **N8**: Considers all eight neighbors (8-connectivity).

```python
# Example with N8 connectivity
labels = ccl(buffer, cs, mode="n8")
```

## API Reference

### `ccl(buffer, cs, mode="n4")`

Performs Connected Component Labeling on the input buffer.

**Parameters:**
- `buffer` (list[list[int]]): 2D list representing the image, where each element is an integer value.
- `cs` (list[int]): List of values considered as foreground pixels (connectivity set).
- `mode` (str, optional): Connectivity mode. Options: "n4", "nd", "n8". Default: "n4".

**Returns:**
- `list[Label]`: List of Label objects, each containing an ID and a list of (y, x) coordinates of pixels in that component.

### `Label` Class

Represents a connected component.

**Attributes:**
- `id` (int): Unique identifier for the label.
- `members` (list[tuple[int, int]]): List of (y, x) coordinates belonging to this component.

**Methods:**
- `add(y, x)`: Adds a pixel coordinate to the label.

### `UnionFind` Class

Internal data structure for efficient label merging.

**Methods:**
- `make_set(item)`: Creates a new set for the item.
- `find(item)`: Finds the root of the set containing the item (with path compression).
- `union(item1, item2)`: Merges the sets containing item1 and item2 (union-by-rank).

## Testing

The script includes built-in test cases. Run the script to execute tests:

```bash
python ccl.py
```

### Test Cases

1. **Basic N4**: 4x8 buffer with 4 separate components.
2. **N4 with Merging**: 2x3 buffer where components merge via intermediate pixels.
3. **Complex N4**: 3x4 buffer with multiple merges resulting in 4 components.

Expected outputs are commented in the code for verification.

## Algorithm Overview

1. **First Pass**: Iterate through each pixel. For foreground pixels, check neighbors based on the selected mode. Assign new labels or merge existing ones using Union-Find.
2. **Second Pass**: Resolve all label equivalences using Union-Find's find operation, creating final component lists.

This approach ensures efficient handling of complex connectivity scenarios without redundant merging operations.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.