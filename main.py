"""Write the Seriously Upgraded Fried Rice recipe to /output/entry.txt."""

import os
import stat
import tempfile

RECIPE = """Brown-Butter Miso Fried Rice (serves 2)
Sauce: 1 tbsp white miso, 1 tbsp soy sauce, 1 tsp mirin, 1 tsp sesame oil, 1/2 tsp sugar.
Pan: 3 cups day-old jasmine rice, 2 eggs, 150g diced bacon, 1 cup sweetcorn, 3 spring onions, 4 garlic cloves, 1 tbsp grated ginger, 1 tbsp butter.
1. Whisk the sauce. Beat eggs with a pinch of salt.
2. Wok on high 2 min until smoking. Fry bacon 3 min until crisp; lift out.
3. Add butter, garlic, ginger; fry 30 sec until golden.
4. Corn in; fry 2 min until charred at the edges.
5. Eggs in; scramble 40 sec, push to one side.
6. Rice in; press flat, fry 3 min undisturbed, then toss 2 min.
7. Sauce over the wok edge; toss 1 min. Bacon and spring onions back in.
Variations: swap bacon for smoked tofu; crown with a fried egg and chilli crisp.
Tips: use day-old rice, cold from the fridge, never fresh. Let the rice sit still so it chars and smokes. Pour sauce on the hot wok edge, not the rice, so grains never steam soggy."""

OUTPUT_PATH = "/output/entry.txt"


def main():
    data = RECIPE.encode("utf-8")
    if not 1 <= len(data) <= 1000:
        raise ValueError("entry must be 1-1000 characters, got %d" % len(data))
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(dir=os.path.dirname(OUTPUT_PATH), prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
        os.replace(tmp_path, OUTPUT_PATH)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
