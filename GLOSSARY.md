# Glossary

**Configuration**: The typesetting of one target document: its text width, fonts, line width, and the spacing and margins of its figures. A journal is one kind of target; an internal report is another. Exactly one Configuration is active at a time.

**Home style**: The colors and colormaps shared by every Configuration, so that a figure looks the same whichever document it goes into.

**Figure**: The whole output: a single row of Panels whose axes share one width and one height, its width a fraction of the active Configuration's text width.

**Panel**: One axes together with the margins it reserves around itself for tick labels, axis labels and, for an Image panel, its colorbar.

**Line panel**: A Panel for curves; it reserves no colorbar.

**Image panel**: A Panel for a field shown in color; it may reserve a colorbar on its right.

**Panel label**: The letter, (a), (b), …, that names each Panel of a Figure holding more than one, in the order of the Panels.
