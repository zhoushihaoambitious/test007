from utils import create_input_files

if __name__ == '__main__':
    # Create input files (along with word map)
    create_input_files(dataset='coco',
                       karpathy_json_path='D:/test/caption_datasets/dataset_coco.json',
                       image_folder='D:/test/images',
                       captions_per_image=5,
                       min_word_freq=5,
                       output_folder='D:/test/images',
                       max_len=50)
