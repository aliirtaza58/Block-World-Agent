class BlockWorldAgent:
    def __init__(self):
        pass

    def solve(self, initial_arrangement, goal_arrangement):
        start = self.to_tuple(initial_arrangement)
        goal = self.to_tuple(goal_arrangement)

        if start == goal:
            return []

        queue = [(0, 0, initial_arrangement, [])]
        visited = {}
        visited[start] = 0

        while queue:
            best_idx = 0
            for i in range(1, len(queue)):
                if queue[i][0] < queue[best_idx][0]:
                    best_idx = i

            priority, move_count, current_state, path = queue.pop(best_idx)
            current_tuple = self.to_tuple(current_state)

            if current_tuple in visited and visited[current_tuple] < move_count:
                continue

            if current_tuple == goal:
                return path

            all_moves = self.get_possible_moves(current_state)

            for move, next_state in all_moves:
                next_tuple = self.to_tuple(next_state)
                new_move_count = move_count + 1

                if next_tuple not in visited or visited[next_tuple] > new_move_count:
                    visited[next_tuple] = new_move_count
                    new_path = path + [move]

                    h = self.heuristic(next_state, goal_arrangement)
                    new_priority = new_move_count + h
                    queue.append((new_priority, new_move_count, next_state, new_path))

        return []

    def heuristic(self, current, goal):
        goal_blocks = {}
        for stack_idx in range(len(goal)):
            for pos in range(len(goal[stack_idx])):
                block = goal[stack_idx][pos]
                # Store what should be below this block
                if pos > 0:
                    goal_blocks[block] = goal[stack_idx][pos - 1]
                else:
                    goal_blocks[block] = None  # On table

        misplaced = 0
        for stack_idx in range(len(current)):
            for pos in range(len(current[stack_idx])):
                block = current[stack_idx][pos]

                if pos > 0:
                    below = current[stack_idx][pos - 1]
                else:
                    below = None  # On table

                if block in goal_blocks:
                    if goal_blocks[block] != below:
                        misplaced += 1

        return misplaced

    def to_tuple(self, arrangement):
        clean = []
        for stack in arrangement:
            if stack:
                clean.append(stack)
        sorted_stacks = sorted(clean)

        result = []
        for stack in sorted_stacks:
            stack_tuple = tuple(stack)
            result.append(stack_tuple)

        return tuple(result)

    def get_possible_moves(self, arrangement):
        moves = []

        for i in range(len(arrangement)):
            if not arrangement[i]:
                continue

            block = arrangement[i][-1]

            new_state = self.make_move(arrangement, i, -1, block)
            moves.append(((block, "Table"), new_state))

            for j in range(len(arrangement)):
                if i != j and arrangement[j]:
                    target_block = arrangement[j][-1]
                    new_state = self.make_move(arrangement, i, j, block)
                    moves.append(((block, target_block), new_state))

        return moves

    def make_move(self, arrangement, from_stack, to_stack, block):
        new_arrangement = []
        for stack in arrangement:
            new_arrangement.append(stack[:])  # Copy each stack

        new_arrangement[from_stack] = new_arrangement[from_stack][:-1]
        if to_stack == -1:
            new_arrangement.append([block])
        else:
            new_arrangement[to_stack] = new_arrangement[to_stack] + [block]
        return new_arrangement