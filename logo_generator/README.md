# Logo generator

Run the two code cells in [goldreich_underground_logo.ipynb](goldreich_underground_logo.ipynb)
with the `emag_venv` kernel. Install rendering dependencies into that environment:

```sh
/home/emag/Documents/work/Doctorate/emag_venv/bin/python -m pip install -r requirements.txt
```

The first cell creates `tunnel_section_with_adit.png` with a small superscript TM
after "Underground Engineering", marking the full two-line company name.
The second creates `tunnel_animation.gif`: grid, white tunnel excavation,
completed adit and walkway without lettering, then the company lettering sliding
in from the right. The tunnel interior is white as soon as it is excavated;
there is no separate interior-mask stage.
The lettering is clipped at the frame edge, moves with eased timing, and holds
at its final position without looping. Each cell can run independently.

Outputs are saved in the notebook kernel's working directory. They do not
automatically replace the original website logo artwork. The home page displays
the GIF once and retains its completed final frame as a static logo. Visitors
with reduced motion enabled see the PNG instead.

Both exports are cropped to the square logo bounds without outer padding.
The outside background matches the site's off-white (`#f7f5f2`); excavated
areas remain white. GIF frames use fixed crop bounds throughout the animation.
