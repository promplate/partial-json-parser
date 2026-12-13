from unittest.mock import patch

import pytest


def test_playground_stops_at_eof():
    pytest.importorskip("rich")
    from partial_json_parser.playground import console, main

    # Bound the loop if the playground incorrectly prompts again after EOF.
    with patch.object(console, "input", side_effect=[EOFError, KeyboardInterrupt]) as prompt:
        main()

    prompt.assert_called_once()
