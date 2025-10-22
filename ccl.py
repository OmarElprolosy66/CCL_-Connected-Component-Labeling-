# MIT License
#
# Copyright (c) 2025 OmarElprolosy66
#
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:
#
# The above copyright notice and this permission notice shall be included in all
# copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
# SOFTWARE.

class UnionFind:
    def __init__(self):
        self.parent = {}
        self.rank   = {}

    def make_set(self, item):
        self.parent[item] = item
        self.rank[item]   = 0

    def find(self, item):
        if self.parent[item] != item:
            self.parent[item] = self.find(self.parent[item])
        return self.parent[item]
    
    def union(self, item1, item2):
        root1 = self.find(item1)
        root2 = self.find(item2)

        if root1 != root2:
            if self.rank[root1] > self.rank[root2]:
                self.parent[root2] = root1
            else:
                self.parent[root1] = root2
                if self.rank[root1] == self.rank[root2]:
                    self.rank[root2] += 1

class Label:
    def __init__(self, id: int):
        self.id = id
        self.members: list[tuple[int, int]] = []

    def add(self, y: int, x: int):
        self.members.append((y, x))

def ccl(buffer: list[list[int]], cs: list[int], mode: str = "n4") -> list[Label]:
    uf:     UnionFind   = UnionFind()
    next_label_id: int = 1

    rows: int = len(buffer)
    cols: int = len(buffer[0])
    label_map: list[list[int]] = [[0] * cols for _ in range(rows)]

    match mode:
        case "n4":
            neighbor_fn = n4
        case "nd":
            neighbor_fn = nd
        case "n8":
            neighbor_fn = n8
        case _:
            raise ValueError(f"Unknown mode: {mode}, choose from 'n4', 'nd', 'n8'")

    # 1 for each pixel
    for y in range(rows):
        for x in range(cols):
            # check in cs
            if buffer[y][x] in cs:
                # check neighbors n4 nd n8
                next_label_id = neighbor_fn(y, x, next_label_id, label_map, uf)
               
    # 2 second pass to resolve labels using union-find
    remap: dict[int, int] = {}
    final_labels: dict[int, Label] = {}
    next_label_id: int = 1

    for y in range(rows):
        for x in range(cols):
            label_id = label_map[y][x]
            
            if label_id == 0: continue
            
            root_id = uf.find(label_id)

            if root_id not in remap:
                remap[root_id] = next_label_id
                final_labels[next_label_id] = Label(next_label_id)
                next_label_id += 1

            new_label_id    = remap[root_id]
            label_map[y][x] = new_label_id
            final_labels[new_label_id].add(y, x)

    return list(final_labels.values())

def n4(y: int, x: int, next_label_id: int, label_map: list[list[int]], uf: UnionFind) -> int:
    # check north is in cs if so return its label
    # check west  is in cs if so return its label
    
    north = label_map[y-1][x] if y > 0 else 0
    west  = label_map[y][x-1] if x > 0 else 0

    connected_labels = [l for l in (north, west) if l != 0] # get non-zero labels

    # first case both have no labels -> create new label and insert the pixel in it
    if len(connected_labels) == 0:
        new_id = next_label_id
        next_label_id += 1

        label_map[y][x] = new_id
        uf.make_set(new_id)

        return next_label_id

    # second case one of them has label and the other is not in cs -> push the pixel to the label existed
    elif len(connected_labels) == 1:
        label_id = connected_labels[0]
        label_map[y][x] = label_id

        return next_label_id
    # third case if both have the same label -> push pixel in that label list
    # forth case if both have diff labels -> merge with any of them the pixel and the other labels members
    else:
        label_id1, label_id2 = connected_labels
        label_map[y][x] = label_id1  # assign one of them for now

        if label_id1 != label_id2:
            # record that these two temporary labels are equivalent
            uf.union(label_id1, label_id2)

    return next_label_id

def nd(y: int, x: int, next_label_id: int, label_map: list[list[int]], uf: UnionFind) -> int:
    # check north_west is in cs if so return its label
    # check north_east  is in cs if so return its label
    north_west = label_map[y-1][x-1] if y > 0 and x > 0 else 0
    north_east = label_map[y-1][x+1] if y > 0 and x < len(label_map[0]) - 1 else 0

    connected_labels = [l for l in (north_west, north_east) if l != 0] # get non-zero labels

    # first case both have no labels -> create new label and insert the pixel in it
    if len(connected_labels) == 0:
        new_id = next_label_id
        next_label_id += 1

        label_map[y][x] = new_id
        uf.make_set(new_id)

        return next_label_id
    
    # second case one of them has label and the other is not in cs -> push the pixel to the label existed
    elif len(connected_labels) == 1:
        label_id = connected_labels[0]
        label_map[y][x] = label_id

        return next_label_id
    
    # third case if both have diff labels -> merge with any of them the pixel and the other labels members
    # forth case if both have the same label -> push pixel in that label list
    else:
        label_id1, label_id2 = connected_labels
        label_map[y][x] = label_id1  # assign one of them for now

        if label_id1 != label_id2:
            # record that these two temporary labels are equivalent
            uf.union(label_id1, label_id2)

    return next_label_id

def n8(y: int, x: int, next_label_id: int, label_map: list[list[int]], uf: UnionFind) -> int:
    # check north is in cs if so return its label
    # check west  is in cs if so return its label
    # check north_west is in cs if so return its label
    # check north_east  is in cs if so return its label
    north      = label_map[y-1][x]     if y > 0 else 0
    west       = label_map[y][x-1]     if x > 0 else 0
    north_west = label_map[y-1][x-1]   if y > 0 and x > 0 else 0
    north_east = label_map[y-1][x+1]   if y > 0 and x < len(label_map[0]) - 1 else 0

    connected_labels = [l for l in (north, west, north_west, north_east) if l != 0] # get non-zero labels
    
    # first case they all have no labels -> create new label and insert the pixel in it
    if len(connected_labels) == 0:
        new_id = next_label_id
        next_label_id += 1

        label_map[y][x] = new_id
        uf.make_set(new_id)

        return next_label_id
    
    # second case one of them has label and the other is not in cs -> push the pixel to the label existed
    elif len(connected_labels) == 1:
        label_id = connected_labels[0]
        label_map[y][x] = label_id

        return next_label_id
    
    # third case if all have the same label -> push pixel in that label list
    # forth case if all have diff labels -> merge with any of them the pixel and the other labels members
    else:
        label_id1 = connected_labels[0]
        label_map[y][x] = label_id1  # assign one of them for now

        for label_id2 in connected_labels[1:]:
            if label_id1 != label_id2:
                # record that these two temporary labels are equivalent
                uf.union(label_id1, label_id2)

    return next_label_id


if __name__ == "__main__":
    buffer = [
    #  x 0, 1, 2, 3, 4, 5, 6, 7    y
        [0, 0, 1, 1, 0, 0, 1, 1],# 0
        [0, 0, 1, 1, 0, 0, 0, 0],# 1
        [1, 1, 0, 0, 1, 1, 0, 0],# 2
        [1, 1, 0, 0, 1, 1, 0, 0],# 3
    ]
    cs = [1]
    labels = ccl(buffer, cs, mode="n4")
    
    ##### print format (y, x) members of each label #####
    for label in labels:
        print(f"Label {label.id}: {label.members}")

    # Expected output:
    # Label 1: [(0, 2), (0, 3), (1, 2), (1, 3)]
    # Label 2: [(0, 6), (0, 7)]
    # Label 3: [(2, 0), (2, 1), (3, 0), (3, 1)]
    # Label 4: [(2, 4), (2, 5), (3, 4), (3, 5)]

    print("\nTest 2: N4 with merging")
    buffer2 = [
    #  x 0, 1, 2    y
        [1, 0, 1], # 0
        [1, 1, 1]  # 1
    ]
    cs2 = [1]
    labels2 = ccl(buffer2, cs2, mode="n4")
    for label in labels2:
        print(f"Label {label.id}: {label.members}")
    # Expected output: Label 1: [(0, 0), (0, 2), (1, 0), (1, 1), (1, 2)]

    print("\nTest 3: N4 with more merging")
    buffer3 = [
    #  x 0, 1, 2, 3    y
        [1, 0, 0, 1],# 0
        [0, 1, 1, 0],# 1
        [1, 1, 0, 1] # 2
    ]
    cs3 = [1]
    labels3 = ccl(buffer3, cs3, mode="n4")
    for label in labels3:
        print(f"Label {label.id}: {label.members}")
    # Expected output:
    # Label 1: [(0, 0)]
    # Label 2: [(0, 3)]
    # Label 3: [(1, 1), (1, 2), (2, 0), (2, 1)]        
    # Label 4: [(2, 3)]