from abc import ABC, abstractmethod


# ── Mixin klasslar ─────────────────────────────────────────────────
class ElectricMixin:
    """Elektr quvvati xususiyatini qo'shadi."""
    def __init__(self, *args, battery_kwh: float = 0, **kwargs):
        super().__init__(*args, **kwargs)
        self.battery_kwh = battery_kwh
        self._charge = 100.0   # foizda

    def charge_status(self) -> str:
        return f"Batareya: {self._charge:.1f}%  ({self.battery_kwh} kWh)"

    def recharge(self, percent: float = 100) -> None:
        self._charge = min(100.0, self._charge + percent)
        print(f"  Quvvatlandi → {self._charge:.1f}%")


class GPSMixin:
    """GPS navigatsiya xususiyatini qo'shadi."""
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._location = (0.0, 0.0)

    def update_location(self, lat: float, lon: float) -> None:
        self._location = (lat, lon)

    def get_location(self) -> str:
        return f"GPS: {self._location[0]:.4f}°N, {self._location[1]:.4f}°E"


# ── Asosiy abstrakt klass ──────────────────────────────────────────
class Vehicle(ABC):
    total_vehicles = 0

    def __init__(self, brand: str, model: str, year: int, **kwargs):
        super().__init__(**kwargs)
        self.brand = brand
        self.model = model
        self.year  = year
        self._speed = 0
        Vehicle.total_vehicles += 1

    @abstractmethod
    def fuel_type(self) -> str:
        pass

    @abstractmethod
    def max_speed(self) -> int:
        pass

    def accelerate(self, kmh: int) -> None:
        self._speed = min(self._speed + kmh, self.max_speed())
        print(f"  {self} → tezlik: {self._speed} km/h")

    def brake(self, kmh: int) -> None:
        self._speed = max(0, self._speed - kmh)
        print(f"  {self} → tezlik: {self._speed} km/h")

    def info(self) -> str:
        return (f"{self.year} {self.brand} {self.model} | "
                f"Yoqilg'i: {self.fuel_type()} | "
                f"Max tezlik: {self.max_speed()} km/h")

    def __str__(self) -> str:
        return f"{self.brand} {self.model}"


# ── Konkret klasslar ───────────────────────────────────────────────
class Car(Vehicle):
    def __init__(self, *args, doors: int = 4, **kwargs):
        super().__init__(*args, **kwargs)
        self.doors = doors

    def fuel_type(self) -> str: return "Benzin"
    def max_speed(self) -> int:  return 220


class ElectricCar(ElectricMixin, GPSMixin, Vehicle):
    """Ko'p meroslilik: Vehicle + ElectricMixin + GPSMixin."""
    def fuel_type(self) -> str: return "Elektr"
    def max_speed(self) -> int:  return 250


class Truck(Vehicle):
    def __init__(self, *args, payload_ton: float = 5.0, **kwargs):
        super().__init__(*args, **kwargs)
        self.payload_ton = payload_ton

    def fuel_type(self) -> str: return "Dizel"
    def max_speed(self) -> int:  return 140

    def load_info(self) -> str:
        return f"Yuk ko'tarish: {self.payload_ton} tonna"


class HybridBus(ElectricMixin, Vehicle):
    def __init__(self, *args, seats: int = 40, **kwargs):
        super().__init__(*args, **kwargs)
        self.seats = seats

    def fuel_type(self) -> str: return "Gibrid (Benzin + Elektr)"
    def max_speed(self) -> int:  return 120


# ── TEST ────────────────────────────────────────────────────────────
if __name__ == "__main__":

    tesla = ElectricCar(
        brand="Tesla", model="Model S", year=2024,
        battery_kwh=100
    )
    prius = HybridBus(
        brand="Toyota", model="Coaster Hybrid", year=2023,
        battery_kwh=8.8, seats=45
    )
    kamaz = Truck(brand="Kamaz", model="6520", year=2022, payload_ton=20)
    nexia = Car(brand="Chevrolet", model="Nexia", year=2023, doors=4)

    vehicles = [tesla, prius, kamaz, nexia]

    print("=" * 50)
    print("Barcha transport vositalari")
    print("=" * 50)
    for v in vehicles:
        print(" ", v.info())

    print("\n" + "=" * 50)
    print("Tesla harakati + GPS")
    print("=" * 50)
    tesla.accelerate(100)
    tesla.accelerate(80)
    tesla.brake(40)
    tesla.update_location(41.2995, 69.2401)
    print(" ", tesla.get_location())
    print(" ", tesla.charge_status())

    print("\n" + "=" * 50)
    print("MRO (Method Resolution Order)")
    print("=" * 50)
    print("ElectricCar MRO:")
    for cls in ElectricCar.__mro__:
        print(f"  → {cls.__name__}")

    print(f"\nJami yaratilgan transport: {Vehicle.total_vehicles}")
