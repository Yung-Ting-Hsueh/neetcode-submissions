class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = sorted(zip(position, speed), reverse=True)
        stack = []
        for pos, spd in cars:
            times = (target - pos) / spd
            # print(f"pos:{pos}, spd:{spd}, times:{times}")
            # 花的時間比第一台車多，會形成一個新的車隊
            # 反之會跟前一台車一起到達
            if len(stack) == 0 or times > stack[-1]:
                # 只紀錄第一台車的時間
                stack.append(times)

        return len(stack)

             
