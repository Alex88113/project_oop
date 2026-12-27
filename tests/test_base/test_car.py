import pytest

from src.project_oop.base.car import Car


class TestCar:
    @pytest.mark.parametrize(
        "brand, model, year",
        [
            ("Toyota", "Camry", 2020),
            ("BMW", "X5", 2015),
            ("Lada", "Vesta", 2023),
            ("Tesla", "Model S", 2024),
            ("Ford", "Focus", 2010),
            ],
        ids=[
            "toyota_camry_2020",
            "bmw_x5_2015",
            "lada_vesta_2023",
            "tesla_model_s_2024",
            "ford_focus_2010",
        ],
        )

    def test_car_creation(self, brand: str, model: str, year: int) -> None:
        car = Car(brand=brand, model=model, year=year)
        assert car,brand == brand
        assert car.model == model
        assert car.year == year

    @pytest.mark.parametrize(
        "brand, model, year",
        [
            (123, "Camry", 2020),      # brand не строка
            ("Toyota", 456, 2020),     # model не строка
            ("Toyota", "Camry", "2020"),  # year не int
        ],
        ids=["brand_int", "model_int", "year_str"],
    )

    def test_car_creation_invalid_type(self, brand, model, year) -> None:
        with pytest.raises(TypeError):
            Car(brand=brand, model=model, year=year)
