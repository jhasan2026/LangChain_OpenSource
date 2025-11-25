from langchain_text_splitters import RecursiveCharacterTextSplitter, Language
text = """
public class Car {

    String color;

    public Car(String carColor) {
        color = carColor;
    }

    public void displayColor() {
        System.out.println("The car color is: " + color);
    }


    // Main method to create objects and call methods
    public static void main(String[] args) {
        // Create two Car objects
        Car car1 = new Car("Red");
        Car car2 = new Car("Blue");

        // Call the method on each object
        car1.displayColor();
        car2.displayColor();
    }
}

"""

java_splitter = RecursiveCharacterTextSplitter.from_language(
    chunk_size=80,
    chunk_overlap=0,
    language=Language.JAVA
)

chunks = java_splitter.split_text(text)

print(len(chunks))

print(chunks)