from torchvision.transforms import transforms
from torch.utils.data import DataLoader
from PneumoniaClassifier.logging.logger import logging
from PneumoniaClassifier.exception.exception import CustomException
from PneumoniaClassifier.entity.config_entity import DataTransformConfig
import sys
import os
import torch
from PIL import Image
from pathlib import Path


class chest_xray:

        def __init__(self, dataframe_or_path, transform):
            self.transform = transform

            # If a path is passed, scan the directory for images and infer labels from parent folder name
            if isinstance(dataframe_or_path, (str, Path)):
                root = Path(dataframe_or_path)
                image_files = [p for p in sorted(root.rglob('*')) if p.suffix.lower() in ('.jpg', '.jpeg', '.png')]
                self.filenames = [str(p) for p in image_files]

                def infer_label(p):
                    parent = p.parent.name.lower()
                    if 'pneumonia' in parent:
                        return 1
                    return 0

                self.labels = torch.tensor([infer_label(p) for p in image_files], dtype=torch.long)

            else:
                # assume dataframe-like with 'filename' and 'label' columns
                self.dataframe = dataframe_or_path
                self.filenames = list(self.dataframe['filename'])
                self.labels = torch.tensor(list(self.dataframe['label']), dtype=torch.long)


        def __len__(self):
            return len(self.filenames)

        def __getitem__(self, index):
            img_path = self.filenames[index]
            label = self.labels[index]
            img = Image.open(img_path).convert('RGB')
            if self.transform:
                img = self.transform(img)
            return img, label
        

class DataTransform:
    def __init__(self,config:DataTransformConfig):
        try:
            logging.info(f"{'>>'*20} Data Transform {'<<'*20}")
            self.config=config
        except Exception as e:
            raise CustomException(e, sys) from e
        
    def transfrom_data(self):
        transform=transforms.Compose([
                                        transforms.Resize((128,128)),
                                        transforms.ToTensor(),
                                        transforms.ConvertImageDtype(torch.float32)
                                    ])
        

        
        train_data = chest_xray(self.config.train_root, transform=transform)
        val_data = chest_xray(self.config.val_root, transform=transform)
        test_data = chest_xray(self.config.test_root, transform=transform)

        train_loader = DataLoader(train_data, batch_size=32, shuffle=True)
        val_loader = DataLoader(val_data, batch_size=32, shuffle=False)
        test_loader = DataLoader(test_data, batch_size=32, shuffle=False)

        os.makedirs(self.config.transform_root_dir, exist_ok=True)

        # Save the DataLoader objects
        torch.save(train_loader, os.path.join(self.config.transform_root_dir, 'train_loader.pth'))
        torch.save(val_loader, os.path.join(self.config.transform_root_dir, 'val_loader.pth'))
        torch.save(test_loader, os.path.join(self.config.transform_root_dir, 'test_loader.pth'))

        logging.info("Saved transformed data to artifacts directory")

        return train_loader,val_loader,test_loader




        