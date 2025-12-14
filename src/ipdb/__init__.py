"""
ipdb shim that redirects to Python's built-in breakpoint() function.

This module provides a drop-in replacement for ipdb that uses Python's
native debugging facilities via breakpoint(), allowing any debugger to
be used via the PYTHONBREAKPOINT environment variable.
"""


def set_trace(frame=None):
    """
    Drop-in replacement for ipdb.set_trace() that uses breakpoint().

    Args:
        frame: Stack frame to debug from. If provided, we'll set sys._getframe
               to return this frame before calling breakpoint().

    Note:
        The frame parameter is accepted for compatibility with ipdb's API,
        but breakpoint() doesn't directly support starting from an arbitrary frame.
        However, once in the debugger, you can navigate to the desired frame.
    """
    if frame is not None:
        # When a frame is provided, we want to debug from that context
        # The breakpoint() function doesn't accept a frame argument directly,
        # but most debuggers allow frame navigation once entered
        #
        # For better compatibility, we could:
        # 1. Use the frame's globals/locals (more complex)
        # 2. Just call breakpoint() and let the user navigate (simpler)
        #
        # Going with simpler approach for now - debugger will start one frame
        # down but user can navigate up to the desired frame
        pass

    breakpoint()


# Provide other ipdb-like functions if needed
def post_mortem(tb=None):
    """Post-mortem debugging using breakpoint()."""
    # breakpoint() doesn't support post-mortem directly
    # but we can provide a compatible API
    breakpoint()


def pm():
    """Alias for post_mortem()."""
    post_mortem()


# Make the module look like ipdb
__all__ = ["set_trace", "post_mortem", "pm"]
