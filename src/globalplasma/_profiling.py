"""The scope-profiler tag of globalplasma's profiling regions.

The regions are opt-in: :mod:`globalplasma` registers the tag on import, so they
record nothing unless the application enables it, e.g. with
``scope_profiler.setup(enable_tags=["globalplasma"])``.
"""

#: Tags of every globalplasma region; the first is the opt-in tag.
PROFILE_TAGS = ("globalplasma",)
