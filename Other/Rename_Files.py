import os
import sys

def rename(type_path, group, type):

    for file in os.listdir(type_path):
        prefix = '_'.join((group, type))

        numbers = file[:-4]
        numbers = numbers.replace('-','_')
        numbers_list = numbers.split('_')
        numbers_list = numbers_list[-(len(numbers_list)-(len(numbers_list)-2)):]
        numbers_list[0] = numbers_list[0].replace("10", "0")
        numbers_list[1] = numbers_list[1].replace("10", "0")

        suffix = '_'.join(numbers_list)
        suffix.replace("10", "0")

        new_name = '_'.join((prefix, suffix))
        new_name = new_name + ".tif"

        os.replace(os.path.join(type_path, file), os.path.join(type_path, new_name))


if __name__ == '__main__':
    reorganized_directory = sys.argv[1]

    groupPath_group_pairs = [[os.path.join(reorganized_directory, group), group] for group in os.listdir(reorganized_directory) if os.path.isdir(os.path.join(reorganized_directory, group))]

    typePath_group_type_pairs = []
    for groupPath_group_pair in groupPath_group_pairs:
        for type in os.listdir(groupPath_group_pair[0]):
            typePath_group_type_pairs.append([os.path.join(groupPath_group_pair[0], type), groupPath_group_pair[1], type])


    for typePath_group_type_pair in typePath_group_type_pairs:
        rename(typePath_group_type_pair[0], typePath_group_type_pair[1], typePath_group_type_pair[2])