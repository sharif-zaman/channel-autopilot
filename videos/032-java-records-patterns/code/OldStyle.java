final class OldPoint {
    private final int x;
    private final int y;

    OldPoint(int x, int y) {
        this.x = x;
        this.y = y;
    }

    int x() { return x; }
    int y() { return y; }

    @Override public boolean equals(Object o) {
        if (this == o) return true;
        if (!(o instanceof OldPoint)) return false;
        OldPoint p = (OldPoint) o;
        return x == p.x && y == p.y;
    }

    @Override public int hashCode() {
        return 31 * x + y;
    }

    @Override public String toString() {
        return "OldPoint[x=" + x + ", y=" + y + "]";
    }
}

class OldDescribe {
    static String describe(Object o) {
        if (o instanceof Integer) {
            Integer i = (Integer) o;
            return "int " + i;
        } else if (o instanceof String) {
            String s = (String) o;
            return "text " + s;
        } else if (o instanceof OldPoint) {
            OldPoint p = (OldPoint) o;
            return "point " + p.x() + "," + p.y();
        }
        return "other " + o;
    }
}
