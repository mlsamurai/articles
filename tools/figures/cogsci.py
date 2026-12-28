"""Figures shared by the lessons of the third course, Computational Cognitive Science: the map of the mind
that grows by one entry per lesson."""

from tools.figures.lib import Figure

COURSE = "Computational Cognitive Science"

PARTS = {
    "brain and model": [(1, "language in the cortex"), (2, "neurons and learning"), (3, "perception as inference")],
    "seeing and attending": [(4, "the ventral stream"), (5, "attention and binding"), (6, "intuitive physics")],
    "memory and knowledge": [(7, "memory as reconstruction"), (8, "cognitive maps"), (9, "concepts"),
                             (10, "compositionality")],
    "learning, choosing, acting": [(11, "reward and planning"), (12, "decisions and biases"),
                                   (13, "causal learning"), (14, "motor control")],
    "language and intelligence": [(15, "language and thought"), (16, "learning from little data"),
                                  (17, "abstraction")],
    "other minds, inner life": [(18, "theory of mind"), (19, "emotion"), (20, "consciousness"),
                                (21, "cognitive architecture")],
}
# what each lesson found about today's AI, filled in as the lessons are written: "has", "in part" or "lacks"
STATUS = {1: "in part", 2: "lacks", 3: "in part", 4: "in part", 5: "in part"}
ROLE = {"has": "enc", "in part": "data", "lacks": "dec"}


def mind_map(current: int) -> Figure:
    """The course's map of the mind with lesson `current` outlined; covered lessons are coloured by STATUS."""
    names = {n: name for members in PARTS.values() for n, name in members}
    covered = ", ".join(f"{names[n]}: {STATUS[n]}" for n in sorted(STATUS) if n <= current)
    fig = Figure(760, 400, alt=f"The course's map of the mind after lesson {current}, {names[current]}. Six parts: "
                 "brain and model, seeing and attending, memory and knowledge, learning, choosing and acting, "
                 "language and intelligence, other minds and inner life, 21 entries in all. Entries covered so "
                 f"far, with how much of each today's AI has: {covered}")
    fig.text(14, 28, "A map of the mind, and how much of it today's AI has", kind="title")
    fig.text(14, 50, "one entry per lesson, coloured once the lesson has tested it", kind="note")
    width, gap = 240, 10
    for k, (title, members) in enumerate(PARTS.items()):
        col, row = k % 3, k // 3
        x, y = 14 + col * (width + gap), 82 + row * 154
        fig.text(x, y, title, kind="subtitle")
        for i, (number, name) in enumerate(members):
            status = STATUS.get(number) if number <= current else None
            role = ROLE[status] if status else "neutral"
            fig.box(x, y + 10 + i * 30, width, 26, role=role, label=f"{number:02d}  {name}",
                    strong=number == current)
    x = 14
    for status in ("has", "in part", "lacks"):
        fig.box(x, 372, 16, 16, role=ROLE[status], label=None, r=4)
        fig.text(x + 22, 385, status, kind="small")
        x += 100
    fig.text(746, 385, "not tested yet: grey", kind="small", anchor="end")
    return fig
