from ..core import plot


def add_top_legend(
    plt: plot.Plot,
    labels: list[str],
    yAnchor: float = 1.2,
    nCol: int = 3,
    handleLength: float = 0.5,
    columnSpacing: float = 1.0
):
    plt.ax.legend(
        labels,
        loc='upper center',
        bbox_to_anchor=(0.5, yAnchor),
        ncol=nCol,
        frameon=False,
        handlelength=handleLength,
        columnspacing=columnSpacing
    )
