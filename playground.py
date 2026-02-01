class PlaygroundFacilities:
    """
    Manage membership pricing for a playground's facilities, including an optional swimming pool.
    Members are represented as a list of ages (ints). Prices are monthly.
    """

    def __init__(
        self,
        child_price: float = 20.0,
        adult_price: float = 30.0,
        senior_price: float = 25.0,
        pool_extra: float = 50.0,
        family_discounts: dict | None = None,
    ):
        # default family discounts: 10% for 3+ members, 15% for 5+ members
        if family_discounts is None:
            family_discounts = {5: 0.15, 3: 0.10}
        # store thresholds sorted high->low for lookup
        self.family_discounts = dict(sorted(family_discounts.items(), reverse=True))
        self.child_price = child_price
        self.adult_price = adult_price
        self.senior_price = senior_price
        self.pool_extra = pool_extra

    def price_by_age(self, age: int) -> float:
        if age < 18:
            return self.child_price
        if age >= 65:
            return self.senior_price
        return self.adult_price

    def calculate_membership_price(self, ages: list[int], months: int = 1, use_pool: bool = False) -> float:
        """
        Calculate total price for given members (ages list) over `months`.
        If use_pool is True, adds pool_extra per person per month.
        Applies family discount based on number of members.
        Returns total rounded to 2 decimals.
        """
        members_count = len(ages)
        monthly_total = 0.0
        for age in ages:
            monthly_total += self.price_by_age(age)
            if use_pool:
                monthly_total += self.pool_extra

        discount = 0.0
        for threshold, pct in self.family_discounts.items():
            if members_count >= threshold:
                discount = pct
                break

        total = monthly_total * (1 - discount) * months
        return round(total, 2)


if __name__ == "__main__":
    # Example usage
    facility = PlaygroundFacilities()
    family_ages = [35, 33, 7]  # two adults + one child
    print(facility.calculate_membership_price(family_ages, months=1, use_pool=False))  # without pool
    print(facility.calculate_membership_price(family_ages, months=1, use_pool=True))   # with pool
    
class choose_your_facility:
    """
    A simple class to choose between different playground facilities.
    """

    def __init__(self, facility_name: str):
        self.facility_name = facility_name

    def get_facility(self) -> str:
        return f"You have chosen the {self.facility_name} facility."
    def calculate_membership_expenses(self, ages: list[int], months: int = 1, use_pool: bool = False) -> float:
        facility = PlaygroundFacilities()
        return facility.calculate_membership_price(ages, months, use_pool   )