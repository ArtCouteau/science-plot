from ..core import plot


def spectral_flux(plt: plot.Plot):
    plt.ax.set_xscale('log')
    plt.ax.minorticks_off()
    plt.ax.set_xlabel(r"$\kappa$", labelpad=-1)

    for h in [0, 1]:
        plt.ax.plot(
            [1, 240],
            [h, h],
            color='gray',
            linewidth=0.6,
            linestyle='--',
            dash_capstyle='round',
            label='_nolegend_'
        )
