import playground as pg 
from playground import choose_your_facility as choose

class test_choose_your_facility:
   choose= pg.choose_your_facility(facility_name="Main Playground")
   expenses= choose.calculate_membership_expenses(ages=[34,45,12], months=3, use_pool=True)
   print(expenses)
    