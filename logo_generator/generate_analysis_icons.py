"""Generate static and animated schematics using the logo's grid and palette."""

from collections.abc import Callable
from functools import partial
from math import cos, sin, tau
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
from matplotlib.axes import Axes
from matplotlib.backends.backend_agg import FigureCanvasAgg
from matplotlib.figure import Figure
from matplotlib.patches import Circle, PathPatch, Rectangle
from matplotlib.path import Path as DrawingPath
from matplotlib.transforms import Affine2D
from PIL import Image

GREEN = "#4B6F44"
GREY = "#A9A9A9"
BROWN = "#8B4513"
OUTPUT = Path(__file__).resolve().parents[1] / "images" / "analysis_schematics"


def draw_grid(ax: Axes) -> None:
    ax.set(xlim=(0, 7), ylim=(0, 7), aspect="equal")
    ax.axis("off")
    ax.add_patch(Rectangle((0, 0), 7, 7, facecolor=GREY, zorder=0))
    for coordinate in range(8):
        ax.plot([coordinate, coordinate], [0, 7], color=GREEN, linewidth=4, zorder=1)
        ax.plot([0, 7], [coordinate, coordinate], color=GREEN, linewidth=4, zorder=1)
    ax.add_patch(
        Rectangle((0, 0), 7, 7, fill=False, edgecolor=GREEN, linewidth=8, zorder=10)
    )


def draw_tbm(ax: Axes, *, rotation: float = 0) -> None:
    ax.add_patch(Circle((3.5, 3.5), 2.55, facecolor="white", edgecolor=GREEN,
                        linewidth=18, zorder=3))
    for angle in range(0, 360, 60):
        transform = Affine2D().rotate_deg_around(3.5, 3.5, angle + rotation) + ax.transData
        ax.add_patch(Rectangle((3.32, 3.5), .36, 2.25, facecolor=GREEN,
                               transform=transform, zorder=4))
        for radius in (1.05, 1.65, 2.18):
            ax.add_patch(Rectangle((3.15, 3.5 + radius - .08), .7, .16,
                                   facecolor=BROWN, transform=transform, zorder=5))
    ax.add_patch(Circle((3.5, 3.5), .5, facecolor=GREEN, zorder=6))
    ax.add_patch(Circle((3.5, 3.5), .17, facecolor="white", zorder=7))


def draw_sem(ax: Axes, *, curved_invert: bool, stage: int = 3) -> None:
    if not curved_invert:
        roof = DrawingPath.arc(0, 180).transformed(
            Affine2D().scale(2).translate(3.5, 3.8)
        )
        vertices = [*roof.vertices, (1.5, 1.2), (5.5, 1.2), (5.5, 3.8), (5.5, 3.8)]
        codes = [*roof.codes, DrawingPath.LINETO, DrawingPath.LINETO,
                 DrawingPath.LINETO, DrawingPath.CLOSEPOLY]
        ax.add_patch(PathPatch(DrawingPath(vertices, codes), facecolor="white",
                               edgecolor=GREEN, linewidth=18, joinstyle="round", zorder=3))
        return
    vertices = [
        (1.25, 1.65),
        (.95, 2.65), (.95, 3.9), (1.55, 4.9),
        (2.35, 6.35), (4.65, 6.35), (5.45, 4.9),
        (6.05, 3.9), (6.05, 2.65), (5.75, 1.65),
    ]
    codes = [DrawingPath.MOVETO] + [DrawingPath.CURVE4] * 9
    vertices.extend([(4.3, .92), (2.7, .92), (1.25, 1.65)])
    codes.extend([DrawingPath.CURVE4] * 3)
    vertices.append((1.25, 1.65))
    codes.append(DrawingPath.CLOSEPOLY)
    section = DrawingPath(vertices, codes)
    if stage == 3:
        ax.add_patch(PathPatch(section, facecolor="white", edgecolor=GREEN,
                               linewidth=18, joinstyle="round", zorder=3))
        return

    # Clip the heading at the bench without drawing a false lining along the floor.
    heading = Rectangle((0, 3.275), 7, 7 - 3.275, transform=ax.transData)
    opening = ax.add_patch(PathPatch(section, facecolor="white", edgecolor="none", zorder=3))
    if stage < 2:
        opening.set_clip_path(heading)
    if stage >= 1:
        lining = ax.add_patch(PathPatch(section, fill=False, edgecolor=GREEN,
                                        linewidth=18, joinstyle="round", zorder=4))
        lining.set_clip_path(heading)


def draw_excavation(ax: Axes, *, stage: int = 3) -> None:
    left_wall_x, right_wall_x = 1.6, 5.4
    floor = (7, 5.15, 3.75, 1.55)[stage]
    if stage:
        ax.add_patch(Rectangle((left_wall_x, floor), right_wall_x - left_wall_x,
                               7 - floor, facecolor="white", zorder=3))
    wall_half_width = 15 / 2 / 72 * 7 / 6
    waler_width = .2
    left_waler_x = left_wall_x + wall_half_width
    right_waler_x = right_wall_x - wall_half_width - waler_width

    for x in (left_wall_x, right_wall_x):
        ax.plot([x, x], [.8, 7], color=GREEN, linewidth=15,
                solid_capstyle="butt", zorder=4)
    for y in (5.6, 4.2, 2.8)[:stage]:
        ax.plot([left_waler_x + waler_width, right_waler_x], [y, y],
                color=BROWN, linewidth=10,
                solid_capstyle="butt", zorder=5)
        for x in (left_waler_x, right_waler_x):
            ax.add_patch(Rectangle((x, y - .24), waler_width, .48,
                                   facecolor=BROWN, zorder=6))
    if stage:
        ax.plot([left_wall_x, right_wall_x], [floor, floor], color=GREEN,
                linewidth=3, zorder=4)


def draw_seismic_3si(ax: Axes, *, sway: float = 1) -> None:
    left, right = [], []
    for y, left_x, right_x in ((1.65, 1.55, 5.55), (2.4, 1.95, 5.8),
                               (4.55, 1.95, 5.95), (5.35, 2.05, 5.9)):
        offset = (sway - 1) * ((left_x + right_x) / 2 - 3.5)
        left.append((left_x + offset, y))
        right.append((right_x + offset, y))
    vertices = [*left, *reversed(right), left[0], left[0]]
    codes = [
        DrawingPath.MOVETO,
        DrawingPath.CURVE4, DrawingPath.CURVE4, DrawingPath.CURVE4,
        DrawingPath.LINETO,
        DrawingPath.CURVE4, DrawingPath.CURVE4, DrawingPath.CURVE4,
        DrawingPath.LINETO, DrawingPath.CLOSEPOLY,
    ]
    ax.add_patch(PathPatch(DrawingPath(vertices, codes), facecolor="white",
                           edgecolor=GREEN, linewidth=15, joinstyle="round", zorder=3))


def draw_ground_movement(ax: Axes, *, progress: float = 3) -> None:
    for index, radius in enumerate((1.5, 2.05, 2.6)):
        visibility = min(1., max(0., progress - index))
        if visibility:
            ax.add_patch(Circle((3.5, 3.5), radius, fill=False, edgecolor="white",
                                alpha=visibility, linewidth=3, linestyle=":",
                                capstyle="round", zorder=3))

    far = 6.05
    near = far - 1.2 * (progress / 3)
    utility = DrawingPath(
        [(1.3, far), (2.4, far), (2.4, near), (3.5, near),
         (4.6, near), (4.6, far), (5.7, far)],
        [DrawingPath.MOVETO] + [DrawingPath.CURVE4] * 6,
    )
    ax.add_patch(PathPatch(utility, fill=False, edgecolor=BROWN, linewidth=8,
                           capstyle="round", zorder=4))

    tunnel_visibility = min(1., max(0., progress))
    if tunnel_visibility:
        ax.add_patch(Circle((3.5, 3.5), .95, facecolor="white", edgecolor=GREEN,
                            alpha=tunnel_visibility, linewidth=12, zorder=5))


def draw_workstation(ax: Axes) -> None:
    for x in (.65, 3.65):
        ax.add_patch(Rectangle((x, 3.25), 2.7, 2.1, facecolor="white",
                               edgecolor=GREEN, linewidth=8, zorder=3))
        ax.plot([x + 1.35, x + 1.35], [2.65, 3.2], color=GREEN, linewidth=8, zorder=4)
        ax.plot([x + .75, x + 1.95], [2.65, 2.65], color=GREEN,
                linewidth=6, solid_capstyle="butt", zorder=4)

    # Grade the elements from a circular tunnel boundary to a rectangular domain.
    rings = []
    for fraction in (0, .07, .2, .43, .7, 1):
        ring = []
        for i in range(24):
            dx, dy = cos(tau * i / 24), sin(tau * i / 24)
            outer_radius = 1 / max(abs(dx) / 1.08, abs(dy) / .76)
            radius = .23 + fraction * (outer_radius - .23)
            ring.append((2 + radius * dx, 4.3 + radius * dy))
        rings.append(ring)
        closed = ring + [ring[0]]
        ax.plot([p[0] for p in closed], [p[1] for p in closed],
                color=GREEN, linewidth=.75, zorder=4)
    for i in range(24):
        ax.plot([ring[i][0] for ring in rings], [ring[i][1] for ring in rings],
                color=GREEN, linewidth=.75, zorder=4)
    ax.add_patch(Circle((2, 4.3), .23, facecolor="white", edgecolor=BROWN,
                        linewidth=2, zorder=5))

    ax.plot([3.95, 6.05], [4.85, 4.85], color=GREEN, linewidth=1.5, zorder=4)
    ax.plot([3.95, 3.95], [3.65, 4.95], color=GREEN, linewidth=1.5, zorder=4)
    curve = DrawingPath(
        [(3.95, 4.75), (4.4, 4.75), (4.5, 3.7), (5, 3.7),
         (5.5, 3.7), (5.6, 4.75), (6.05, 4.75)],
        [DrawingPath.MOVETO] + [DrawingPath.CURVE4] * 6,
    )
    ax.add_patch(PathPatch(curve, fill=False, edgecolor=BROWN, linewidth=3, zorder=5))
    ax.plot([5, 5], [3.65, 4.85], color=GREEN, linewidth=1,
            linestyle="--", zorder=4)

    ax.add_patch(Rectangle((.45, 2.05), 6.1, .2, facecolor=BROWN, zorder=6))
    for x in (.85, 6.15):
        ax.plot([x, x], [.85, 2.05], color=GREEN, linewidth=9,
                solid_capstyle="butt", zorder=4)
    ax.add_patch(Rectangle((1.45, 2.3), 2, .17, facecolor="white",
                           edgecolor=GREEN, linewidth=2, zorder=5))
    ax.add_patch(Rectangle((4.25, 2.3), 1.15, .55, facecolor="white",
                           edgecolor=GREEN, linewidth=1.5, zorder=5))
    for y in (2.43, 2.58, 2.73):
        ax.plot([4.4, 5.2], [y, y], color=GREEN, linewidth=1, zorder=6)


def draw_shop_talk(ax: Axes) -> None:
    bench = DrawingPath(
        [(.5, 5.2), (.5, 6.5), (6.5, 6.5), (6.5, .8),
         (5.2, .8), (5.2, 5.2), (.5, 5.2)],
        [DrawingPath.MOVETO] + [DrawingPath.LINETO] * 5 + [DrawingPath.CLOSEPOLY],
    )
    ax.add_patch(PathPatch(bench, facecolor="white", edgecolor=BROWN,
                           linewidth=6, joinstyle="miter", zorder=3))

    for x, y in ((4.6, 3.65), (4.6, 2.35)):
        ax.add_patch(Circle((x, y), .48, facecolor="white", edgecolor=GREEN,
                            linewidth=5, zorder=4))
        ax.add_patch(Circle((x, y), .34, fill=False, edgecolor=BROWN,
                            linewidth=2, zorder=5))

    for x, y, handle_dx, handle_dy in (
        (5.7, 3.65, -.24, .13),  # Top mug
        (5.7, 2.35, -.24, -.13),  # Bottom mug
    ):
        ax.add_patch(Circle((x + handle_dx, y + handle_dy), .13, facecolor="white",
                            edgecolor=GREEN, linewidth=2, zorder=5))
        ax.add_patch(Circle((x, y), .23, facecolor="white", edgecolor=GREEN,
                            linewidth=2.5, zorder=6))
        ax.add_patch(Circle((x, y), .15, facecolor=BROWN, zorder=7))


    # Pickup in plan: open bed below the cab, bonnet facing into the workshop.
    for x in (.76, 2.7):
        for y in (1.05, 3.45):
            ax.add_patch(Rectangle((x, y), .34, .65, facecolor=GREEN, zorder=3))
    ax.add_patch(Rectangle((1, .65), 1.8, 3.85, facecolor="white",
                           edgecolor=GREEN, linewidth=5, zorder=4))
    ax.add_patch(Rectangle((1.2, .9), 1.4, 1.55, facecolor=GREY,
                           edgecolor=GREEN, linewidth=2.5, zorder=5))
    ax.add_patch(Rectangle((1.12, 2.65), 1.56, 1.15, facecolor=GREY,
                           edgecolor=GREEN, linewidth=2.5, zorder=5))
    ax.add_patch(Rectangle((1.35, 2.88), 1.1, .64, facecolor="white",
                           edgecolor=GREEN, linewidth=2, zorder=6))
    ax.plot([1.15, 2.65], [4.15, 4.15], color=GREEN, linewidth=2, zorder=5)
    for x in (.82, 2.8):
        ax.add_patch(Rectangle((x, 3.2), .18, .24, facecolor=GREEN, zorder=6))


def save_icon(fig: Figure, name: str) -> None:
    metadata = {"Title": name.replace("_", " ").title(),
                "Description": "Original code-generated schematic; not a design drawing."}
    fig.savefig(OUTPUT / f"{name}.svg", facecolor="white", metadata=metadata)
    fig.savefig(OUTPUT / f"{name}.png", dpi=160, facecolor="white")


def render_frame(draw: Callable[[Axes], None]) -> Image.Image:
    fig = Figure(figsize=(3.2, 3.2), dpi=100)
    canvas = FigureCanvasAgg(fig)
    ax = fig.add_axes((0, 0, 1, 1))
    draw_grid(ax)
    draw(ax)
    canvas.draw()
    return Image.frombytes("RGBA", canvas.get_width_height(),
                           canvas.buffer_rgba().tobytes()).convert("RGB")


def smoothstep(progress: float) -> float:
    return progress * progress * (3 - 2 * progress)


def crossfade(start: Image.Image, end: Image.Image) -> list[Image.Image]:
    return [Image.blend(start, end, smoothstep(i / 10)) for i in range(1, 10)]


def save_gif(name: str, frames: list[Image.Image], durations: int | list[int]) -> None:
    frames[0].save(OUTPUT / f"{name}.gif", save_all=True, append_images=frames[1:],
                   duration=durations, loop=0, optimize=True)
    print(f"Generated {name}.gif")


def save_staged_gif(name: str, stages: list[Image.Image]) -> None:
    frames, durations = [], []
    for i, stage in enumerate(stages):
        frames.append(stage)
        durations.append(1600 if i == len(stages) - 1 else 700)
        frames.extend(crossfade(stage, stages[(i + 1) % len(stages)]))
        durations.extend([60] * 9)
    save_gif(name, frames, durations)


def save_animations() -> None:
    save_gif("shield_tbm", [
        render_frame(partial(draw_tbm, rotation=60 * i / 30)) for i in range(30)
    ], 80)
    save_staged_gif("soft_ground_sem", [
        render_frame(partial(draw_sem, curved_invert=True, stage=stage)) for stage in range(4)
    ])
    save_staged_gif("deep_excavation", [
        render_frame(partial(draw_excavation, stage=stage)) for stage in range(4)
    ])
    save_gif("seismic_3si", [
        render_frame(partial(draw_seismic_3si, sway=sin(tau * i / 60))) for i in range(60)
    ], 60)

    frames = [render_frame(partial(draw_ground_movement, progress=0))]
    durations = [700]
    for stage in range(3):
        for i in range(1, 11):
            progress = stage + smoothstep(i / 10)
            frames.append(render_frame(partial(draw_ground_movement, progress=progress)))
            durations.append((1600 if stage == 2 else 450) if i == 10 else 60)
    frames.extend(crossfade(frames[-1], frames[0]))
    durations.extend([60] * 9)
    save_gif("ground_movement", frames, durations)


def main() -> None:
    OUTPUT.mkdir(parents=True, exist_ok=True)
    names = ("shield_tbm", "soft_ground_sem", "hard_ground_sem", "deep_excavation",
             "seismic_3si", "ground_movement", "workstation", "shop_talk")
    for name in names:
        fig, ax = plt.subplots(figsize=(6, 6))
        fig.subplots_adjust(left=0, right=1, bottom=0, top=1)
        draw_grid(ax)
        if name == "shield_tbm":
            draw_tbm(ax)
        elif name == "deep_excavation":
            draw_excavation(ax)
        elif name == "seismic_3si":
            draw_seismic_3si(ax)
        elif name == "ground_movement":
            draw_ground_movement(ax)
        elif name == "workstation":
            draw_workstation(ax)
        elif name == "shop_talk":
            draw_shop_talk(ax)
        else:
            draw_sem(ax, curved_invert=name == "soft_ground_sem")
        save_icon(fig, name)
        plt.close(fig)
        print(f"Generated {name}.svg and {name}.png")
    save_animations()


if __name__ == "__main__":
    main()
