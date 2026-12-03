"""One-pound banana cake: equal weights, very ripe bananas."""

ENTRY = "One-Pound Banana Cake: 1 lb (454 g) each of plain flour, butter, caster sugar, eggs (about 8) and very ripe bananas. Mash the bananas. Cream butter and sugar until pale, beat in the eggs one at a time, fold in the flour, then the bananas. Bake in a lined 9-inch tin at 170 C for 55-60 min, until a skewer comes out clean. Cool 10 min in the tin. Variations: swap 100 g flour for cocoa for a chocolate banana cake; add 100 g chopped walnuts and a pinch of cinnamon. Tips: use black-spotted bananas for flavour; never overmix or the crumb turns tough; if the top browns early, cover loosely with foil."

OUTPUT_PATH = "/output/entry.txt"


def main():
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    # Report the length so a quick local run shows the gate fits.
    print("wrote", len(ENTRY), "characters")


if __name__ == "__main__":
    main()
