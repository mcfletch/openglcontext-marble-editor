"""What the editor's window is: GLFW, and no navigation beside the map."""
from OpenGLContext.context import Context
from OpenGLContext.ui.overlay import OverlayStackMixin

from marble_editor.app import EditorContext


def test_it_is_a_context_with_the_overlay():
    assert issubclass(EditorContext, Context)
    assert issubclass(EditorContext, OverlayStackMixin)


def test_it_opens_a_glfw_window():
    assert EditorContext.windowSystemName == 'glfw'


def test_the_map_is_all_that_moves_the_view():
    """No movement mode, and no free-fly camera to fight the map for it."""
    assert not EditorContext.resolveDefinition().navigation
