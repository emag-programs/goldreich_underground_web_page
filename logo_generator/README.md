# Logo generator

## Analysis schematics

Run `python generate_analysis_icons.py` with the same environment and dependencies
to regenerate eight schematic icons in `../images/analysis_schematics/` as SVG and
PNG. They use the logo's 7-by-7 grid and green, grey and brown palette:

- Shield TBM cutterhead.
- Soft-ground SEM horseshoe with a shallow curved invert.
- Hard-ground SEM semicircular roof, vertical walls and flat invert.
- Deep excavation cross-section with three levels of props.
- Seismic 3SI box swaying laterally, with curved side walls.
- Ground movement around an excavation, with dotted contours and one utility
  line bending toward the opening.
- Analysis workstation with a graded ground mesh refined towards the tunnel,
  settlement curve and calculation sheet;
  no mug.
- Shop Talk workshop plan with a pickup truck at the bottom-left, an L-shaped
  workbench, and two stools together at the right-hand leg, each with a coffee mug.

The same script generates five looping GIFs for the Service Products page.
The TBM rotates continuously, the seismic box sways from side to side, and the
SEM, deep excavation and ground movement animations hold on their completed
stages before fading back to the start. Visitors with reduced motion enabled
see the corresponding SVGs instead. To regenerate only the GIFs, run
`python -c "from generate_analysis_icons import save_animations; save_animations()"`
from this directory.

In `draw_shop_talk`, each mug has its own `(x, y, handle_dx, handle_dy)` row:
adjust the last two values to move that mug's handle.

These are illustrative category symbols, not design drawings. Regenerating them
updates the local image files; publishing them is a separate step.

## Company logo

Run the two code cells in [goldreich_underground_logo.ipynb](goldreich_underground_logo.ipynb)
with the `emag_venv` kernel. Install rendering dependencies into that environment:

```sh
/home/emag/Documents/work/Doctorate/emag_venv/bin/python -m pip install -r requirements.txt
```

The first cell creates `tunnel_section_with_adit.png` with a small superscript TM
after "Underground Engineering", marking the full two-line company name.
The second creates `tunnel_animation.gif`: grid, white tunnel excavation,
completed adit and walkway without lettering, then the company lettering sliding
in from the right. The excavation stages transition with eased crossfades. The
tunnel interior is white as soon as it is excavated; there is no separate
interior-mask stage. The lettering is clipped at the frame edge, slides in with
a quicker ease-out, and holds at its final position without looping. Each cell
can run independently.

Outputs are saved in the notebook kernel's working directory. They do not
automatically replace the original website logo artwork. The home page displays
the GIF once and retains its completed final frame as a static logo. Visitors
with reduced motion enabled see the PNG instead.

Both exports are cropped to the square logo bounds without outer padding.
The outside background matches the site's off-white (`#f7f5f2`); excavated
areas remain white. GIF frames use fixed crop bounds throughout the animation.
