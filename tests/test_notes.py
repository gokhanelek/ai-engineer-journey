from notes import add_note, delete_note, get_next_id, note_stats, search_notes, sort_notes


def test_add_note_appends_and_returns_note():
    notes = []
    note = add_note(notes, "süt al")
    assert note == {"id": 1, "text": "süt al"}
    assert len(notes) == 1


def test_add_note_rejects_empty_text():
    notes = []
    assert add_note(notes, "   ") is None
    assert notes == []


def test_get_next_id_after_delete():
    notes = [{"id": 1, "text": "a"}, {
        "id": 2, "text": "b"}, {"id": 3, "text": "c"}]
    delete_note(2, notes)
    assert get_next_id(notes) == 4


def test_search_is_case_insensitive():
    notes = [{"id": 1, "text": "Süt al"}]
    assert len(search_notes(notes, "SÜT")) == 1


def test_delete_note_returns_none_for_unknown_id():
    notes = [{"id": 1, "text": "a"}, {
        "id": 2, "text": "b"}, {"id": 3, "text": "c"}]
    assert delete_note(5, notes) is None


def test_get_next_id_returns_one_for_empty_list():
    assert get_next_id([]) == 1


def test_note_stats_handles_empty_list():
    check_stats = note_stats([])
    assert check_stats["count"] == 0


def test_sort_notes_does_not_change_original_list():
    notes = [{"id": 1, "text": "ccc"}, {
        "id": 2, "text": "a"}, {"id": 3, "text": "bb"}]
    backup = notes.copy()
    sort_notes(notes, by="length")
    assert notes == backup


def test_search_notes_not_equal_return_empty_list():
    notes = [{"id": 1, "text": "ccc"}, {"id": 2, "text": "a"}, {"id": 3, "text": "bb"}]
    assert search_notes(notes, "ff") == []