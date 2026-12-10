# The Configuration is process-wide

The active Configuration and the save format are set once per process (`set_config`, `set_save_format`), not passed to each Figure, against the rule of explicit dependencies through constructors. Matplotlib's typesetting (usetex, fonts, the LaTeX preamble) lives in its global rcParams and is read when a Figure is drawn, on save, not when it is built, so a per-Figure Configuration would have to re-enter its own rc context around both; one line at the top of a script switches every Figure it makes to another target, which is the use the package serves.
