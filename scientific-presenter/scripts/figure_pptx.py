"""Export the grouped-plot helper's marks and independent native labels."""
from io import BytesIO
from matplotlib.colors import to_hex
from matplotlib.text import Text
from matplotlib.transforms import Bbox


def export(fig, filename, dpi):
    try:
        from pptx import Presentation
        from pptx.util import Pt
        from figure_labels import add_label
        from text_blocks import write_block
    except ImportError as exc:
        raise ValueError("Install python-pptx>=1.0 for PowerPoint export") from exc

    deck = Presentation()
    width, height = fig.get_size_inches() * 72
    deck.slide_width, deck.slide_height = Pt(width), Pt(height)
    slide = deck.slides.add_slide(deck.slide_layouts[6])
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    # Matplotlib retains off-scale tick artists that it does not draw.
    hidden = set()
    for ax in fig.axes:
        for axis in (ax.xaxis, ax.yaxis):
            lo, hi = sorted(axis.get_view_interval())
            eps = (hi-lo)*1e-10
            for tick in axis.get_major_ticks() + axis.get_minor_ticks():
                if not lo-eps <= tick.get_loc() <= hi+eps:
                    hidden.update((tick.label1, tick.label2))
    labels = []
    for t in fig.findobj(Text):
        if t in hidden or not t.get_visible() or not t.get_text().strip():
            continue
        b = t.get_window_extent(renderer).transformed(fig.dpi_scale_trans.inverted())
        labels.append((t, b, t.get_alpha()))
    # Preserve layout and tick locations while rendering a text-free layer.
    try:
        for t, _, _ in labels:
            t.set_alpha(0)
        for i, ax in enumerate(fig.axes, 1):
            x, y, w, h = ax.get_position().bounds
            area = Bbox.from_bounds(x*width, y*height, w*width, h*height).padded(5)
            stream = BytesIO()
            fig.savefig(stream, format='png', dpi=dpi, transparent=True,
                        bbox_inches=Bbox.from_extents(*(area.extents/72)))
            pic = slide.shapes.add_picture(stream, Pt(area.x0), Pt(height-area.y1),
                                           Pt(area.width), Pt(area.height))
            pic.name = f'Panel {i} marks'
    finally:
        for t, _, alpha in labels:
            t.set_alpha(alpha)

    legend=[]
    for i, (t, b, _) in enumerate(labels, 1):
        if t in fig.texts:
            size=t.get_fontsize()
            for j,line in enumerate(t.get_text().splitlines()):
                x,y=b.x0*72,height-b.y1*72+size*(1+j*1.2)
                legend.append(dict(start=j==0,runs=[(line,size,'DejaVu Sans',t.get_weight()=='bold',False,
                                         to_hex(t.get_color())[1:])],angle=0,size=size,x=x,y=y,
                                   box=(x,y-size,b.x1*72,y+size*.2)))
            continue
        cx, cy = (b.x0+b.x1)*36, height-(b.y0+b.y1)*36
        w, h = b.width*72, b.height*72
        angle = t.get_rotation()
        if angle % 180 == 90:
            w, h = h, w
        size = t.get_fontsize()
        w += 2
        h = max(h, size*1.12)
        add_label(slide, i, t.get_text(), cx, cy, w, h, -angle, size, size*1.16,
                  'DejaVu Sans', t.get_weight() == 'bold', False, to_hex(t.get_color())[1:])
    if legend:
        write_block(slide,legend,True)
    deck.core_properties.author = deck.core_properties.last_modified_by = ''
    deck.core_properties.comments = ''
    deck.save(str(filename))
