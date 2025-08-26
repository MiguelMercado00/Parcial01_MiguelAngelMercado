from django.test import TestCase
from .models import Flight

class FlightModelTest(TestCase):

    def setUp(self):
        Flight.objects.create(name="Flight A", type="National", price=100)
        Flight.objects.create(name="Flight B", type="International", price=200)

    def test_flight_creation(self):
        flight_a = Flight.objects.get(name="Flight A")
        flight_b = Flight.objects.get(name="Flight B")
        self.assertEqual(flight_a.type, "National")
        self.assertEqual(flight_b.price, 200)

    def test_flight_count(self):
        flights = Flight.objects.all()
        self.assertEqual(flights.count(), 2)

    def test_flight_price(self):
        flight_a = Flight.objects.get(name="Flight A")
        self.assertEqual(flight_a.price, 100)