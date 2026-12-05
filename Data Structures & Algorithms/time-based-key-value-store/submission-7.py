class TimeMap:

    def __init__(self):
        self.timemap = dict()

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.timemap.keys():
            self.timemap[key] = [(value, timestamp)]
        else:
            self.timemap[key].append((value, timestamp))

    def get(self, key: str, timestamp: int) -> str:
        if key in self.timemap.keys():
            list_vals = self.timemap[key]

            if timestamp >= list_vals[-1][1]:
                return list_vals[-1][0]
            elif timestamp < list_vals[0][1]:
                return ""

            idx_l = 0
            idx_r = len(list_vals) - 1

            while idx_l <= idx_r:
                idx_m = (idx_l + idx_r) // 2
                if list_vals[idx_m][1] == timestamp:
                    return list_vals[idx_m][0]
                elif list_vals[idx_m][1] > timestamp:
                    idx_r = idx_m - 1
                else:
                    idx_l = idx_m + 1
                
            if idx_l > 0:
                return list_vals[idx_l-1][0]
        return ""