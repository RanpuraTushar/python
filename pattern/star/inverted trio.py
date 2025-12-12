# # 22. Print inverted triangle pattern
# * * * *
#   * * *
#     * *
#       *

rows = 4
for i in range(rows, 0, -1):
    # spaces increase, stars decrease
    print(" " * (rows - i) * 2 + "* " * i)