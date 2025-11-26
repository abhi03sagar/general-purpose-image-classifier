import tensorflow as tf
# Change: Assign modules directly from tf.keras to avoid import errors
layers = tf.keras.layers
models = tf.keras.models
datasets = tf.keras.datasets
import matplotlib.pyplot as plt
import numpy as np

def main():
    # --- 1. Data Loading ---
    print("Loading CIFAR-10 Dataset...")
    # CIFAR-10 images are 32x32 pixels with 3 color channels (R, G, B)
    (train_images, train_labels), (test_images, test_labels) = datasets.cifar10.load_data()

    # Normalize pixel values to be between 0 and 1
    # This is critical for Neural Networks to converge faster
    train_images, test_images = train_images / 255.0, test_images / 255.0

    print(f"Training Data Shape: {train_images.shape}") # Should be (50000, 32, 32, 3)

    class_names = ['Airplane', 'Automobile', 'Bird', 'Cat', 'Deer',
                   'Dog', 'Frog', 'Horse', 'Ship', 'Truck']

    # --- 2. Data Visualization ---
    print("Visualizing first 5 images...")
    plt.figure(figsize=(10,2))
    for i in range(5):
        plt.subplot(1, 5, i+1)
        plt.xticks([])
        plt.yticks([])
        plt.grid(False)
        plt.imshow(train_images[i])
        # The CIFAR labels happen to be arrays, which is why you need the extra index
        plt.xlabel(class_names[train_labels[i][0]])
    plt.show()

    # --- 3. Build the CNN Model ---
    # We use the 'Sequential' API which allows us to stack layers like lego blocks
    print("\nBuilding CNN Architecture...")
    model = models.Sequential()

    # Feature Extraction (Convolution + Pooling)
    # Conv2D(filters, kernel_size, activation, input_shape)
    model.add(layers.Conv2D(32, (3, 3), activation='relu', input_shape=(32, 32, 3)))
    model.add(layers.MaxPooling2D((2, 2)))
    
    model.add(layers.Conv2D(64, (3, 3), activation='relu'))
    model.add(layers.MaxPooling2D((2, 2)))
    
    model.add(layers.Conv2D(64, (3, 3), activation='relu'))

    # Classification (Flatten + Dense)
    model.add(layers.Flatten())
    model.add(layers.Dense(64, activation='relu'))
    model.add(layers.Dense(10)) # Output layer: 10 classes

    # Print model summary (Crucial for debugging dimensions)
    model.summary()

    # --- 4. Compile and Train ---
    # Sparse Categorical Crossentropy is used when labels are integers (0-9), not one-hot vectors
    model.compile(optimizer='adam',
                  loss=tf.keras.losses.SparseCategoricalCrossentropy(from_logits=True),
                  metrics=['accuracy'])

    print("\nStarting Training (This may take a few minutes)...")
    history = model.fit(train_images, train_labels, epochs=10, 
                        validation_data=(test_images, test_labels))

    # --- 5. Evaluation ---
    print("\nEvaluating Model...")
    test_loss, test_acc = model.evaluate(test_images,  test_labels, verbose=2)
    print(f"\nTest Accuracy: {test_acc*100:.2f}%")

    # Save the model for future use
    model.save('cifar10_classifier.keras')
    print("Model saved as cifar10_classifier.keras")

    # --- 6. Plot Training History ---
    # This graph proves you didn't just overfit the data
    plt.plot(history.history['accuracy'], label='accuracy')
    plt.plot(history.history['val_accuracy'], label = 'val_accuracy')
    plt.xlabel('Epoch')
    plt.ylabel('Accuracy')
    plt.ylim([0.5, 1])
    plt.legend(loc='lower right')
    plt.show()

if __name__ == "__main__":
    main()