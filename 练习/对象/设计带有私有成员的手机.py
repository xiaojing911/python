class huawei_mate_xt:
    __is_5g_enable = True

    def __check_5g(self):
        if self.__is_5g_enable == True:
            print("遥遥领先")

    def call_by_5g(self):
        print("华为")
        self.__check_5g()

huawei = huawei_mate_xt()
huawei.call_by_5g()