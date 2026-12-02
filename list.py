# fruits = ['apple', 'banana', 'mango', 'kiwi', 'berry']
# mixed_data_types = ['Sumit', 21, 5.5, 'unmarried', {'address': 'ktm'}]
# print(mixed_data_types)
# it_companies = ['Facebook', 'Google', 'Microsoft',
# 'Apple', 'IBM', 'Oracle', 'Amazon']
# print(it_companies)
# print(len(it_companies))
# print(it_companies[::3])
# it_companies[0] = 'Samsung'
# print(it_companies)
# it_companies.append('Samsung')
# print(it_companies)
# it_companies.insert(4, 'JLL')
# print(it_companies)
# it_companies[1] = it_companies[1].upper()
# print(it_companies)
# result = "#;".join(it_companies)
# print(result)
# does_exist = 'Facebook' in it_companies
# print(does_exist)
# it_companies.sort(reverse=True)
# print(it_companies[3:-3])
# middle = len(it_companies)//2
# it_companies.pop(middle)
# it_companies.remove('Facebook')
# it_companies.pop()
# it_companies.clear()
# del it_companies
# print(it_companies)
# front_end = ['HTML', 'CSS', 'JS', 'React', 'Redux']
# back_end = ['Node', 'Express', 'MongoDB']
# join = front_end + back_end
# full_stack = join.copy()
# full_stack.insert(5, 'Python')
# full_stack.insert(6, 'SQL')
# print(full_stack)
# ages = [19, 22, 19, 24, 20, 25, 26, 24, 25, 24]
# ages.sort()
# median = (ages[4]+ages[5])/2
# average = sum(ages)/len(ages)
# min_diff = abs(min(ages)-average)
# max_diff = abs(max(ages)-average)
# print(ages)
# print(min(ages))
# print(max(ages))
# print(median)
# print(average)
# print(min_diff)
# print(max_diff)
countries = [
    'Afghanistan',
    'Albania',
    'Algeria',
    'Andorra',
    'Angola',
    'Antigua and Barbuda',
    'Argentina',
    'Armenia',
    'Australia',
    'Austria',
    'Azerbaijan',
    'Bahamas',
    'Bahrain',
    'Bangladesh',
    'Barbados',
    'Belarus',
    'Belgium',
    'Belize',
    'Benin',
    'Bhutan',
    'Bolivia',
    'Bosnia and Herzegovina',
    'Botswana',
    'Brazil',
    'Brunei',
    'Bulgaria',
    'Burkina Faso',
    'Burundi',
    'Cabo Verde',
    'Cambodia',
    'Cameroon',
    'Canada',
    'Central African Republic',
    'Chad',
    'Chile',
    'China',
    'Colombia',
    'Comoros',
    'Congo, Democratic Republic of the',
    'Congo, Republic of the',
    'Costa Rica',
    "Côte d'Ivoire",
    'Croatia',
    'Cuba',
    'Cyprus',
    'Czech Republic',
    'Denmark',
    'Djibouti',
    'Dominica',
    'Dominican Republic',
    'East Timor (Timor-Leste)',
    'Ecuador',
    'Egypt',
    'El Salvador',
    'Equatorial Guinea',
    'Eritrea',
    'Estonia',
    'Eswatini',
    'Ethiopia',
    'Fiji',
    'Finland',
    'France',
    'Gabon',
    'Gambia',
    'Georgia',
    'Germany',
    'Ghana',
    'Greece',
    'Grenada',
    'Guatemala',
    'Guinea',
    'Guinea-Bissau',
    'Guyana',
    'Haiti',
    'Honduras',
    'Hungary',
    'Iceland',
    'India',
    'Indonesia',
    'Iran',
    'Iraq',
    'Ireland',
    'Israel',
    'Italy',
    'Jamaica',
    'Japan',
    'Jordan',
    'Kazakhstan',
    'Kenya',
    'Kiribati',
    'Korea, North',
    'Korea, South',
    'Kuwait',
    'Kyrgyzstan',
    'Laos',
    'Latvia',
    'Lebanon',
    'Lesotho',
    'Liberia',
    'Libya',
    'Liechtenstein',
    'Lithuania',
    'Luxembourg',
    'Madagascar',
    'Malawi',
    'Malaysia',
    'Maldives',
    'Mali',
    'Malta',
    'Marshall Islands',
    'Mauritania',
    'Mauritius',
    'Mexico',
    'Micronesia',
    'Moldova',
    'Monaco',
    'Mongolia',
    'Montenegro',
    'Morocco',
    'Mozambique',
    'Myanmar',
    'Namibia',
    'Nauru',
    'Nepal',
    'Netherlands',
    'New Zealand',
    'Nicaragua',
    'Niger',
    'Nigeria',
    'North Macedonia',
    'Norway',
    'Oman',
    'Pakistan',
    'Palau',
    'Palestine',
    'Panama',
    'Papua New Guinea',
    'Paraguay',
    'Peru',
    'Philippines',
    'Poland',
    'Portugal',
    'Qatar',
    'Romania',
    'Russia',
    'Rwanda',
    'Saint Kitts and Nevis',
    'Saint Lucia',
    'Saint Vincent and the Grenadines',
    'Samoa',
    'San Marino',
    'Sao Tome and Principe',
    'Saudi Arabia',
    'Senegal',
    'Serbia',
    'Seychelles',
    'Sierra Leone',
    'Singapore',
    'Slovakia',
    'Slovenia',
    'Solomon Islands',
    'Somalia',
    'South Africa',
    'South Sudan',
    'Spain',
    'Sri Lanka',
    'Sudan',
    'Suriname',
    'Sweden',
    'Switzerland',
    'Syria',
    'Tajikistan',
    'Tanzania',
    'Thailand',
    'Togo',
    'Tonga',
    'Trinidad and Tobago',
    'Tunisia',
    'Turkey',
    'Turkmenistan',
    'Tuvalu',
    'Uganda',
    'Ukraine',
    'United Arab Emirates',
    'United Kingdom',
    'United States',
    'Uruguay',
    'Uzbekistan',
    'Vanuatu',
    'Vatican City',
    'Venezuela',
    'Vietnam',
    'Yemen',
    'Zambia',
    'Zimbabwe'
]
first, second, third, fourth, fifth, sixth, seventh, *rest = countries
print(first)

# countries_len = len(countries)
# if countries_len % 2 == 0:
#    middle = countries_len//2
# else:
#    middle = countries_len//2+1
# first_half = countries[:middle]
# second_half = countries[middle:]
# print(len(first_half))
# print(len(second_half))

# print(len(countries))
# middle = len(countries)/2
# print(middle)
# print(countries[97])
