from pprint import pprint
import csv
import re


# читаем адресную книгу в формате CSV в список contacts_list
with open("phonebook_raw.csv", encoding="utf-8") as f:
    rows = csv.reader(f, delimiter=",")
    contacts_list = list(rows)

for contact in contacts_list[1:]:
    full_name = ' '.join(contact[:3])
    name_parts = full_name.split()

    if len(name_parts) >= 1:
        contact[0] = name_parts[0]
    if len(name_parts) >= 2:
        contact[1] = name_parts[1]
    if len(name_parts) >= 3:
        contact[2] = name_parts[2]

    if contact[5]:
        # Форматирование номера телефона
        pattern = r"(\+7|8)?\s*\(?(\d{3})\)?[\s-]?(\d{3})[\s-]*(\d{2})[\s-]*(\d{2})[\s*]?\.?"
        replacement = r"+7(\2)\3-\4-\5"
        contact[5] = re.sub(pattern, replacement, contact[5])

        add_pattern = r"(\+7\(\d{3}\)\d{3}-\d{2}-\d{2})\s*\(?доб\.?\s*(\d+)\)?"
        add_replacement = r"\1 доб.\2"
        contact[5] = re.sub(add_pattern, add_replacement, contact[5])

fio_groups = {}

for i, contact in enumerate(contacts_list):
    if i == 0:
        continue

    fio_key = f"{contact[0]} {contact[1]}"

    # Ищем совпадения в уже сгруппированных записях
    found_group = None
    for group_key in fio_groups.keys():
        search_pattern = rf'^{re.escape(contact[0])}\s+{re.escape(contact[1])}'
        mobj = re.match(search_pattern, group_key)
        if mobj:
            found_group = group_key
            break

    if found_group:
        fio_groups[found_group].append((i, contact))
    else:
        fio_groups[fio_key] = [(i, contact)]

final_contacts = [contacts_list[0]]     # заголовок

for fio, contacts in fio_groups.items():
    if len(contacts) == 1:
        final_contacts.append(contacts[0][1])
    else:
        merged_contact = contacts[0][1].copy()

        for idx, contact in contacts[1:]:
            for i in range(len(merged_contact)):
                if not merged_contact[i] and contact[i]:
                    merged_contact[i] = contact[i]
        final_contacts.append(merged_contact)

# Выводим финальный результат
print("\nФинальная адресная книга:")
for contact in final_contacts:
    print(contact)

with open("phonebook.csv", "w", encoding="utf-8") as f:
    datawriter = csv.writer(f, delimiter=',')

    datawriter.writerows(final_contacts)
