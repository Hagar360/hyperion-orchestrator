import sys
from collections import Counter
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

RESULTS_DIR = Path(__file__).resolve().parent.parent / "results"


def build_tree(n):
    nodes = []
    edges = []
    next_leaf = [0]

    def visit(k, depth):
        index = len(nodes)
        nodes.append({"label": k, "depth": depth, "x": 0})
        if k <= 2:
            nodes[index]["x"] = next_leaf[0]
            next_leaf[0] += 1
        else:
            left = visit(k - 1, depth + 1)
            right = visit(k - 2, depth + 1)
            edges.append((index, left))
            edges.append((index, right))
            nodes[index]["x"] = (nodes[left]["x"] + nodes[right]["x"]) / 2
        return index

    visit(n, 0)
    return nodes, edges


def draw(n):
    nodes, edges = build_tree(n)
    frequency = Counter(node["label"] for node in nodes)
    fig, ax = plt.subplots(figsize=(12, 5.5))
    for parent, child in edges:
        ax.plot(
            [nodes[parent]["x"], nodes[child]["x"]],
            [-nodes[parent]["depth"], -nodes[child]["depth"]],
            color="gray",
            zorder=1,
        )
    for node in nodes:
        repeated = frequency[node["label"]] > 1
        ax.scatter(
            node["x"],
            -node["depth"],
            s=1400,
            color="#f4a261" if repeated else "#8ecae6",
            edgecolor="black",
            zorder=2,
        )
        ax.text(node["x"], -node["depth"], f"R({node['label']})", ha="center", va="center", zorder=3)
    ax.set_title(
        f"Recursion tree for R({n}): {len(nodes)} calls, {len(frequency)} distinct subproblems "
        "(orange = recomputed)",
        pad=20,
    )
    ax.margins(y=0.12)
    ax.axis("off")
    fig.tight_layout()
    RESULTS_DIR.mkdir(exist_ok=True)
    path = RESULTS_DIR / f"case3_recursion_tree_n{n}.png"
    fig.savefig(path, dpi=150)
    plt.close(fig)
    return path


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    print(draw(n))


if __name__ == "__main__":
    main()