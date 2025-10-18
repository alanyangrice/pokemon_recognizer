import os
import pandas as pd
import torch
from torch.utils.data import Dataset
from skimage import io

class PokemonDataset(Dataset):
    def __init__(self, csv_file, root_dir, transform=None):
        self.annotations = pd.read_csv(csv_file)
        self.root_dir = root_dir
        self.transform = transform
        self.label_to_index = {label: index for index, label in enumerate(self.annotations.iloc[:, 1].unique())}

    def __len__(self):
        return len(self.annotations)  # 1025

    def __getitem__(self, index):
        img_path = os.path.join(self.root_dir, self.annotations.iloc[index, 0])
        image = io.imread(img_path)
        label_str = self.annotations.iloc[index, 1]
        y_label = torch.tensor(self.label_to_index[label_str])

        if self.transform:
            image = self.transform(image)

        return (image, y_label)
