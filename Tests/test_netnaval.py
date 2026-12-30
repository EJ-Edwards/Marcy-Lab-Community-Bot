import pytest
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "Games", "NetNaval-main"))

from rooms import Room


class TestRoom:
    def setup_method(self):
        # Clear rooms before each test
        Room.rooms.clear()

    def test_create_room(self):
        room = Room(123)
        assert room.host_id == 123
        assert room.players == [123]
        assert room.turn_index == 0
        assert room.pin in Room.rooms
        assert Room.rooms[room.pin] == room

    def test_generate_pin_unique(self):
        pins = set()
        for _ in range(100):
            pin = Room.generate_pin()
            assert 1000 <= int(pin) <= 9999
            pins.add(pin)
        # With random 4-digit pins, collisions are possible but unlikely
        # This mainly tests the format
        assert all(len(p) == 4 for p in pins)

    def test_get_room(self):
        room = Room(123)
        found = Room.get_room(room.pin)
        assert found is room
        assert Room.get_room("9999") is None

    def test_get_room_by_thread(self):
        room = Room(123)
        room.thread_id = "thread_123"
        found = Room.get_room_by_thread("thread_123")
        assert found is room
        assert Room.get_room_by_thread("thread_456") is None

    def test_add_player(self):
        room = Room(123)
        assert room.add_player(456) is True
        assert 456 in room.players
        assert 456 in room.boards
        assert 456 in room.ships
        assert 456 in room.radars

    def test_add_player_max_two(self):
        room = Room(123)
        room.add_player(456)
        assert room.add_player(789) is False
        assert 789 not in room.players

    def test_add_player_duplicate(self):
        room = Room(123)
        assert room.add_player(123) is True
        assert room.players == [123]

    def test_remove_player(self):
        room = Room(123)
        room.add_player(456)
        room.remove_player(456)
        assert 456 not in room.players
        assert 456 not in room.boards
        assert 456 not in room.ships
        assert 456 not in room.radars

    def test_remove_last_player_deletes_room(self):
        room = Room(123)
        room.remove_player(123)
        assert room.pin not in Room.rooms

    def test_remove_nonexistent_player(self):
        room = Room(123)
        room.remove_player(456)
        assert room.players == [123]

    def test_get_current_player(self):
        room = Room(123)
        assert room.get_current_player() == 123
        room.add_player(456)
        assert room.get_current_player() == 123

    def test_switch_turn(self):
        room = Room(123)
        room.add_player(456)
        room.switch_turn()
        assert room.turn_index == 1
        assert room.get_current_player() == 456
        room.switch_turn()
        assert room.turn_index == 0
        assert room.get_current_player() == 123

    def test_switch_turn_single_player(self):
        room = Room(123)
        room.switch_turn()
        assert room.turn_index == 0

    def test_touch(self):
        room = Room(123)
        before = room.last_activity
        room.touch()
        assert room.last_activity >= before

    def test_board_initialization(self):
        room = Room(123)
        board = room.boards[123]
        assert len(board) == 10
        assert all(len(row) == 10 for row in board)
        assert all(cell == "~" for row in board for cell in row)

    def test_radar_initialization(self):
        room = Room(123)
        radar = room.radars[123]
        assert len(radar) == 10
        assert all(len(row) == 10 for row in radar)
        assert all(cell == "~" for row in radar for cell in row)

    def test_ships_initialization(self):
        room = Room(123)
        assert room.ships[123] == []
