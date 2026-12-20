seed = "wsgmctdp"
password_start = 1568
password_len = 16

start_idx = password_start - 1
min_pass_len = start_idx + password_len

password = list(seed)
round_num = 1
while len(password) < min_pass_len:
    start_slice = round_num - 1
    end_slice = start_slice + round_num
    password.extend(password[start_slice:end_slice][::-1])
    round_num += 1

print("The password is {}".format("".join(password[start_idx : start_idx + password_len])))
