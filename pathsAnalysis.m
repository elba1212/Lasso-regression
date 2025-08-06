if strcmp(experiment,'behavioral')
    % behavioral
    global  analysisPath  fullLogPath dataPath figuresPath MRIanalyisisPath
    mydir  = pwd;
    idcs   = strfind(mydir,'\');
    newdir = mydir(1:idcs(end-2));
    fullLogPath = [newdir '\Eden and Ella\BAHAVIORAL EXP\task\stimuli_and_log\Log\'];
    analysisPath = mydir(1:idcs(end));
    dataPath =[analysisPath 'data\behavioral_new\'];
    figuresPath =[analysisPath 'figures\behavioral_new\'];
    night_subjects =[101:115,701:715];
    day_subjects = [201:215, 801:815];
     num_groups = 2;
     nSessions = 3;
    nMorphs =66;
    Repetitions =6;

elseif strcmp(experiment,'behavioral2')
      % behavioral 2 sessions
      global  analysisPath  fullLogPath dataPath figuresPath MRIanalyisisPath
      mydir  = pwd;
      idcs   = strfind(mydir,'\');
      newdir = mydir(1:idcs(end-1));
      fullLogPath = [newdir '\Eden and Ella\BAHAVIORAL EXP\task\stimuli_and_log\Log\'];
      analysisPath = mydir(1:idcs(end));
      dataPath =[analysisPath 'data\behavioral\'];
      figuresPath =[analysisPath 'figures\3sessions_500-600\'];
      night_subjects =[501:515];
      day_subjects = [601:615];
      num_groups = 2;
      nSessions = 2;
      nMorphs =66;
      Repetitions =6;
        
    
elseif strcmp(experiment,'MRI')
    % MRI:
    global  analysisPath  fullLogPath dataPath figuresPath MRIanalyisisPath qestioniers_file
    mydir  = pwd;
    idcs   = strfind(mydir,'\');
    newdir = mydir(1:idcs(end-1));
    fullLogPath = [newdir 'task\stimuli_and_log\Log\'];
    analysisPath = mydir(1:idcs(end));
    dataPath =[analysisPath 'data\MRI\'];
    BehavMoelingPath = 'C:\Users\paltiele.WISMAIN\Dropbox (Weizmann Institute)\PhD\Learning_faces\Max-and-Ella\BehavModellingAnalysis\';
    figuresPath =[analysisPath, 'figures\MRI\'];
    MRIanalyisisPath = [analysisPath ,'data\ImageOutput\'];
    qestioniers_file = [analysisPath, 'data\Questionnaires\questionnaireData.xlsx'];
    learningAnalysisPath = ['C:\Users\paltiele.WISMAIN\Dropbox (Weizmann Institute)\PhD\Learning_faces\Max-and-Ella\BehavModellingAnalysis\EllaModelling\Scripts'];

    night_subjects =  [1102,1103:1104,1106:1109,1112:1117,1119:1121,1123:1146];
    day_subjects =  [1201, 1203:1208,1210:1221,1223:1225,1228:1245];
    num_groups = 2;
nSessions = 3;
    nMorphs =66;
    Repetitions =6;

elseif strcmp(experiment,'EEG')
  %EEG
    global  analysisPath  fullLogPath dataPath figuresPath MRIanalyisisPath qestioniers_file logPathZ
    mydir  = pwd;
    idcs   = strfind(mydir,'\');
    newdir = mydir(1:idcs(end-1));
    fullLogPath = ['C:\Users\paltiele.WISMAIN\Dropbox (Weizmann Institute)\PhD\Learning_faces\EEG experiment\data\Task log\']; 
    logPathZ = ['Z:\Ella\EEG\data\EEG\clean EEG\'];
    analysisPath = mydir(1:idcs(end));
    dataPath =[analysisPath 'data\EEG\'];

    figuresPath =[analysisPath 'figures\EEG\'];
    night_subjects =[3001:3007,3009:3025, 3027:3042, 3044:3045];
    day_subjects = [];
    num_groups = 1;
    nSessions = 3;
    nMorphs =66;
    Repetitions =6;

elseif strcmp(experiment,'all')
    % behavioral from all three experiment (behavioral, EEG, and FMRI
   mydir  = pwd;
      idcs   = strfind(mydir,'\');
    analysisPath = mydir(1:idcs(end));
    dataPath =[analysisPath 'data\all\'];
    figuresPath =[analysisPath 'figures\all\'];
    night_subjects = [101:115,701:715,1102,1103:1104,1106:1109,1112:1117,1119:1121,1123:1146,3001:3007,3009:3025, 3027:3042, 3044:3045] ;
    day_subjects = [201:215, 801:815, 1201, 1203:1208,1210:1221,1223:1225,1228:1245];
    num_groups = 2;
    nSessions = 3;
    nMorphs =66;
elseif strcmp(experiment,'Max')
  %MRI Max computer
global  analysisPath  fullLogPath dataPath figuresPath MRIanalyisisPath
mydir  = pwd;
idcs   = strfind(mydir,'\');
newdir = mydir(1:idcs(end-1));
fullLogPath = [newdir 'Eden and Ella\BAHAVIORAL EXP\task\stimuli_and_log\Log\'];
% analysisPath = mydir(1:idcs(end));
analysisPath = 'C:\Users\maxb.WISMAIN\Dropbox (Weizmann Institute)\Max-and-Ella\analysis\'
dataPath =[analysisPath 'data\'];

figuresPath =[analysisPath 'figures\MRI\'];
MRIanalyisisPath = ['C:\Users\maxb.WISMAIN\Dropbox (Weizmann Institute)\Max-and-Ella\MRI Analysis\'];
nSessions = 3;
    nMorphs =66;
    Repetitions =6;

elseif strcmp(experiment,'ichilov')
    nSessions = 2;
    load('morphs_ichilov.mat') % If it is on the limited 27 morphs version
    nMorphs =27;
    Repetitions =8;


end