# import collections

# def solve():
#     M = int(input("Enter rows : ").strip())
#     N = int(input("Enter cols : ").strip())
#     grid = []
#     for _ in range(M):
#         grid.append(list(map(int, input().split())))

#     start_row, start_col = map(int, input().split())
#     dest_row, dest_col = map(int, input().split())
    
#     move_rule_x, move_rule_y = map(int, input().split())

#     # Initial direction can be considered as the move_rule itself for the first "forward" move
#     # The problem states "the given move rule (x, y) which helps in finding the location for the next move."
#     # Let's assume the initial orientation/direction is aligned with the move_rule.
#     initial_dx = move_rule_x
#     initial_dy = move_rule_y

#     queue = collections.deque()
#     # State: (row, col, current_dx, current_dy, moves)
#     queue.append((start_row, start_col, initial_dx, initial_dy, 0))

#     # Visited set: (row, col, current_dx, current_dy)
#     visited = set()
#     visited.add((start_row, start_col, initial_dx, initial_dy))

#     def rotate_clockwise(dx, dy):
#         # (0, 1) -> (1, 0)  (Right to Down)
#         # (1, 0) -> (0, -1) (Down to Left)
#         # (0, -1) -> (-1, 0) (Left to Up)
#         # (-1, 0) -> (0, 1) (Up to Right)
#         return dy, -dx

#     def rotate_anticlockwise(dx, dy):
#         # (0, 1) -> (-1, 0) (Right to Up)
#         # (-1, 0) -> (0, -1) (Up to Left)
#         # (0, -1) -> (1, 0) (Left to Down)
#         # (1, 0) -> (0, 1) (Down to Right)
#         return -dy, dx

#     def rotate_180(dx, dy):
#         # (dx, dy) -> (-dx, -dy)
#         return -dx, -dy

#     while queue:
#         r, c, cur_dx, cur_dy, moves = queue.popleft()

#         if r == dest_row and c == dest_col:
#             print(moves)
#             return

#         # Try all 4 possible actions:

#         # 1. Move Forward
#         next_r_f, next_c_f = r + cur_dx, c + cur_dy
#         if 0 <= next_r_f < M and 0 <= next_c_f < N and grid[next_r_f][next_c_f] == 0: # Assuming 0 is traversable
#             if (next_r_f, next_c_f, cur_dx, cur_dy) not in visited:
#                 visited.add((next_r_f, next_c_f, cur_dx, cur_dy))
#                 queue.append((next_r_f, next_c_f, cur_dx, cur_dy, moves + 1))

#         # 2. Rotate Right (Clockwise)
#         next_dx_r, next_dy_r = rotate_clockwise(cur_dx, cur_dy)
#         if (r, c, next_dx_r, next_dy_r) not in visited:
#             visited.add((r, c, next_dx_r, next_dy_r))
#             queue.append((r, c, next_dx_r, next_dy_r, moves + 1))

#         # 3. Rotate Left (Anticlockwise)
#         next_dx_l, next_dy_l = rotate_anticlockwise(cur_dx, cur_dy)
#         if (r, c, next_dx_l, next_dy_l) not in visited:
#             visited.add((r, c, next_dx_l, next_dy_l))
#             queue.append((r, c, next_dx_l, next_dy_l, moves + 1))

#         # 4. Rotate Backward (180 degrees)
#         next_dx_b, next_dy_b = rotate_180(cur_dx, cur_dy)
#         if (r, c, next_dx_b, next_dy_b) not in visited:
#             visited.add((r, c, next_dx_b, next_dy_b))
#             queue.append((r, c, next_dx_b, next_dy_b, moves + 1))

#     print("-1") # If destination is not reachable

# solve()


import sys

def solve():
    X = input()
    Y = input()
    S, R = map(int, input().split())

    len_X = len(X)
    Y_rev = Y[::-1]

    # dp[i] = (min_total_substrings, min_string_factor) for X[:i]
    # Initialize with a very large number for total_substrings and string_factor
    # (infinity for total_substrings will ensure we pick the path with fewest substrings first)
    # (float('inf') for min_string_factor for tie-breaking)
    dp = [(float('inf'), float('inf')) for _ in range(len_X + 1)]
    dp[0] = (0, 0) # Base case: empty string

    for i in range(1, len_X + 1):
        for j in range(i):
            substring_X = X[j:i]
            sub_len = i - j

            # Option 1: Form X[j:i] from Y
            # Check if substring_X is present in Y
            if Y.find(substring_X) != -1: # Efficiently check if substring_X is in Y
                prev_total_substrings, prev_string_factor = dp[j]
                if prev_total_substrings != float('inf'): # Ensure dp[j] is reachable
                    current_total_substrings = prev_total_substrings + 1
                    current_string_factor = prev_string_factor + S

                    # Compare and update dp[i]
                    if current_total_substrings < dp[i][0]:
                        dp[i] = (current_total_substrings, current_string_factor)
                    elif current_total_substrings == dp[i][0] and current_string_factor < dp[i][1]:
                        dp[i] = (current_total_substrings, current_string_factor)

            # Option 2: Form X[j:i] from Y_rev
            # Check if substring_X is present in Y_rev
            if Y_rev.find(substring_X) != -1: # Efficiently check if substring_X is in Y_rev
                prev_total_substrings, prev_string_factor = dp[j]
                if prev_total_substrings != float('inf'): # Ensure dp[j] is reachable
                    current_total_substrings = prev_total_substrings + 1
                    current_string_factor = prev_string_factor + R

                    # Compare and update dp[i]
                    if current_total_substrings < dp[i][0]:
                        dp[i] = (current_total_substrings, current_string_factor)
                    elif current_total_substrings == dp[i][0] and current_string_factor < dp[i][1]:
                        dp[i] = (current_total_substrings, current_string_factor)

    # The result is in dp[len_X]
    min_total_substrings, min_string_factor = dp[len_X]

    if min_total_substrings == float('inf'):
        # This case should ideally not happen if X can always be formed
        # or if the problem guarantees a solution.
        # If it happens, it means X cannot be formed.
        print("-1") # Or some other indicator for impossible
    else:
        print(min_string_factor)

# For faster input/output in competitive programming
# sys.stdin.readline
# sys.stdout.write

solve()