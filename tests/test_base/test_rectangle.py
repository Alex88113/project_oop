import pytest

from src.project_oop.base.rectangle import Rectangle


class TestRectangle:
    @pytest.mark.parametrize(
        "length, width",
        [
            (5, 3),
            (10.5, 4.2),
            (0, 10),
            (1, 1),
            (100.0, 0.5),
        ],
        ids=[
            "int_values",
            "float_values",
            "zero_length",
            "square",
            "large_and_small",
        ],
    )

    def test_create_rectangle(self, length: float | int, width: float | int) -> None:
        rect = Rectangle(length=length, width=width)
        assert rect.length == length
        assert rect.width == width

    @pytest.mark.parametrize(
        "length, width",
        [
            (5, 3),
            (10.5, 4.2),
            (0, 10),
            (1, 1),
            (100.0, 0.5),
        ],
        ids=[
            "int_values",
            "float_values",
            "zero_length",
            "square",
            "large_and_small",
        ],
        )

    def test_types_values(self, length: float | int, width: float | int) -> None:
        rect = Rectangle(length=length, width=width)
        assert isinstance(rect.length, (float, int))
        assert isinstance(rect.length, (float, int))

    @pytest.mark.parametrize(
        "length, width, expected_area, expected_perimeter",
        [
            (5, 3, 15, 16.0),
            (10.5, 4.2, 44.1, 29.4),
            (0, 10, 0, 20.0),
            (1, 1, 1, 4.0),
            (100.0, 0.5, 50.0, 201.0),
        ],
        ids=[
            "int_values",
            "float_values",
            "zero_length",
            "square",
            "large_and_small",
        ],
    )

    def test_display_method(
        self,
        length: float | int,
        width: float | int,
        expected_area: float,
        expected_perimeter: float,
        capsys: pytest.CaptureFixture[str]
    ) -> None:
        rect = Rectangle(length=length, width=width)
        rect.display_info()

        captured = capsys.readouterr()
        assert f"The area of a rectangle = {float(expected_area)} см." in captured.out
        assert f"The perimeter of a rectangle = {float(expected_perimeter)} см." in captured.out

    @pytest.mark.parametrize(
        "length, width",
        [
            (-1, 5),
            (-10.5, 3.2),
            (-1, -1),
            (-0.1, 0),
            (-100, 100),
            ],
        ids=["int_values", "float_values", "zero_length", "square", "large_and_small"],
        )

    def test_on_negative(self, length: float | int, width: float | int) -> None:
        with pytest.raises(ValueError):
            Rectangle(length=length, width=width)

    @pytest.mark.parametrize(
        "length, width",
        [
            ("5", 3),
            (5, "3"),
            (None, 3),
            (5, None),
            ([], 3),
            (5, []),
            ({}, 3),
            ("5", {}),
            (True, "3"),
            ("5", False),
            (3.5, "abc"),
        ],
        ids=[
            "length_str",
            "width_str",
            "length_none",
            "width_none",
            "length_list",
            "width_list",
            "length_dict",
            "width_dict",
            "length_bool",
            "width_bool",
            "both_invalid",
        ],
    )

    def test_type_invalid_error(self, length: float | int, width: float | int) -> None:
        with pytest.raises(TypeError):
            Rectangle(length=length, width=width)
