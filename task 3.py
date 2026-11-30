ot_D_do_G = 15
ot_A_do_G = 10
ot_G_do_B = 11
ot_A_do_B = 8
ot_V_do_G = 17
# нужно доехать от джонатана до В. центра по прямой, надо найти отрезок,
# вычислим (от а до г + от б до г) - от а до б и получим нужный нам отрезок
ostanovak_na_G = (ot_A_do_G + ot_A_do_B) - ot_A_do_B
ot_D_do_V = ot_D_do_G + ot_G_do_B - ostanovak_na_G
print("от Джонатана до В. центра ", ot_D_do_V, "км")


