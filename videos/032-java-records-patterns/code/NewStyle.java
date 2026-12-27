record Point(int x, int y) {}

class NewDescribe {
    static String describe(Object o) {
        return switch (o) {
            case Integer i -> "int " + i;
            case String s -> "text " + s;
            case Point(int x, int y) -> "point " + x + "," + y;
            default -> "other " + o;
        };
    }
}
