from docopt import docopt


def test_failed_alternative_does_not_increment_the_successful_alternative():
    usage = "Usage: prog -v (-v run | -v stop)\n\nOptions:\n  -v  Verbose."
    assert docopt(usage, argv=["-v", "-v", "stop"])["-v"] == 2
    assert docopt(usage, argv=["-v", "-v", "run"])["-v"] == 2


def test_failed_alternative_does_not_append_option_values():
    usage = (
        "Usage: prog -x VALUE (-x VALUE run | -x VALUE stop)\n\n"
        "Options:\n  -x VALUE  Item."
    )
    parsed = docopt(usage, argv=["-x", "one", "-x", "two", "stop"])
    assert parsed["-x"] == ["one", "two"]
