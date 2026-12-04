const mongoose = require('mongoose');
mongoose.connect('mongodb://localhost:27017/lectureDB')
  .then(async () => {
    const db = mongoose.connection.db;
    const lectures = await db.collection('lectures').find().sort({createdAt: -1}).limit(3).toArray();
    lectures.forEach(l => {
      console.log('---');
      console.log('Title:', l.title);
      console.log('Status:', l.status);
      console.log('ErrorMsg:', l.errorMessage);
      console.log('ProcessingStage:', l.processingStage);
      console.log('Summary:', l.summary ? l.summary.substring(0, 100) + '...' : null);
    });
    process.exit(0);
  })
  .catch(err => {
    console.error(err);
    process.exit(1);
  });
