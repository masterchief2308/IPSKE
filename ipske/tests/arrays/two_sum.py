from ipske.algorithm_engine.arrays.two_sum import TwoSumSolver

if __name__ == "__main__":
    ts = TwoSumSolver()
    print(ts.solve_with_timing([2, 7, 11, 15], 9)) 
    print(ts.get_space_info())
    print(ts.get_timing_info()) 
    print(ts.solve_with_timing([3, 2, 4], 6))       
    print(ts.get_space_info())
    print(ts.get_timing_info())
    print(ts.solve_with_timing([3, 3], 6))
    print(ts.get_space_info())
    print(ts.get_timing_info())          