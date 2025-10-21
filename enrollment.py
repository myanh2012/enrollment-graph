#Myanh Nguyen
#Lab2: enrollment

import numpy as np
import matplotlib.pyplot as plt

class Enrollment:
    def __init__(self, age_file = 'age.txt', enrollment_file = 'enrollment.csv'):
        self.convert = 1000000
        try: # read age groups file
            with open(age_file,'r') as f:
                self.age_groups = [line.strip() for line in f]
        except IOError:
            print(f'Can not open : {age_file}')
            raise SystemExit()

        try: #read in enrollment file
            self.data = np.loadtxt(enrollment_file, delimiter=',',dtype = int)
        except IOError:
            print(f'Can not open : {enrollment_file}')
            raise SystemExit()

        self.start_year = 2014
        self.years = [ f'{y}-{y+1}' for y in range(self.start_year, self.start_year + 10)]
        self.yearly_total_enrollment = self.data.sum(axis=0) # 0 for  columns, 1 for rows

    def general_plot(self,title, x_value, y_label, y_value, legends = None):
        plt.figure(figsize=(10,8))
        plt.title(title)
        plt.xlabel('years')
        plt.ylabel(y_label)
        plt.xticks(rotation=45)

        if isinstance(y_value, np.ndarray) and y_value.ndim == 2:
            for row in y_value:
                plt.plot(x_value, row / self.convert, label = self.age_groups)
        else:
            plt.plot(x_value, y_value / self.convert)

        if legends:
            plt.legend(legends, loc = 'center left', bbox_to_anchor = (1.0,0.5)) #loc: location of legend

        plt.tight_layout()
        plt.grid()
        plt.show()

    def total_enrollment_trend(self):
        """plot total age group enrollments by trend for 10 years"""
        title = 'Total enrollments trend from all age group'
        y_label = 'Enrollments (millions)'
        y_value = self.yearly_total_enrollment
        x_value = self.years

        self.general_plot(title, x_value, y_label, y_value)

    def all_age_group_trend(self):
        """all age group trend for the last 10 years"""
        title = 'All age group enrollments'
        y_label = 'Enrollments (millions)'
        y_value = self.data
        x_value = self.years
        legends = self.age_groups

        self.general_plot(title, x_value, y_label, y_value, legends)

    def ageGroup_in_given_year(self, year):
        """Plot enrolment trend by age group over 10 years"""
        if year not in self.years:
            raise ValueError(f'{year} is not a valid age group')

        idx = self.years.index(year)
        year_data = self.data[:, idx]

        plt.bar(self.age_groups, year_data/ self.convert)
        plt.xticks(self.age_groups, rotation=45)
        plt.title(f'Enrollment of each age group in year {year}')
        plt.xlabel('Age groups')
        plt.ylabel(f'Number of enrollments (millions)')
        plt.grid(axis = 'y')
        plt.tight_layout()
        plt.show()

    def get_max_enrollment(self):
        """return the yearly max enroll ment"""
        return np.max(self.yearly_total_enrollment)

    def get_min_enrollment(self):
        """return the yearly min enroll ment"""
        return np.min(self.yearly_total_enrollment)

class main():
    e = Enrollment()
    e.ageGroup_in_given_year('2014-2015')
    e.total_enrollment_trend()
    e.all_age_group_trend()
    print('max = ', e.get_max_enrollment())
    print('min = ', e.get_min_enrollment())


main()
