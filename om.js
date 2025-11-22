let v = 0;
const func = (arr, n) => {
  if (arr[0] !== 0) return console.log("0");

  for (let i = 1; i < n; i++) {
    if (arr[i] !== v + 1) {
      return console.log(arr[i] - 1);
    } else {
      v = v + 1;
    }
  }
};

func([0, 1, 2, 3, 4, 5, 7], 9);
