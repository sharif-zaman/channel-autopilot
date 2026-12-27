import java.util.*;

public class Compare {
    public static void main(String[] args) {
        OldPoint oldPoint = new OldPoint(3, 4);
        Point point = new Point(3, 4);
        boolean oldEq = oldPoint.equals(new OldPoint(3, 4));
        boolean newEq = point.equals(new Point(3, 4));
        System.out.println("old class: " + oldPoint + ", equals " + oldEq);
        System.out.println("record:    " + point + ", equals " + newEq);

        boolean same = true;
        List<String> results = new ArrayList<>();
        Object[] things = {7, "hi", new Point(3, 4), 2.5};
        Object[] oldThings = {7, "hi", new OldPoint(3, 4), 2.5};
        for (int i = 0; i < things.length; i++) {
            String a = OldDescribe.describe(oldThings[i]);
            String b = NewDescribe.describe(things[i]);
            same &= a.equals(b);
            results.add(b);
        }
        System.out.println("describe: " + String.join(" | ", results));
        System.out.println("old and new give the same answers: " + same);
    }
}
